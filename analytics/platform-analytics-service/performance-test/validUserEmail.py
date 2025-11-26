import requests
import json
import boto3
import argparse
import constantsOkta
import psycopg2
import logging
import re
import time

from multiprocessing import Process

class update_users_from_okta():

    def __init__(self, okta_url, okta_token, print_only):
        self.okta_url = okta_url
        self.okta_token = okta_token
        self.print_only = print_only

    def update_request_to_okta(self, path, user_name, user_email):
        final_url = self.okta_url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'SSWS ' + self.okta_token
        }
        data = json.dumps({
            'profile': {    
                'login': user_name,
                'email': user_email
            }
        })        
        resp = requests.post(final_url, headers = headers, data = data)
        return resp

    def get_request_to_okta(self, path):
        final_url = self.okta_url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'SSWS ' + self.okta_token
        }
        resp = requests.get(final_url, headers = headers, verify=False)
        return resp

    def update_okta_user(self, user_id, user_name, user_email):
        url = '/api/v1/users/' + user_id
        if not self.print_only:
            logging.info("Updating user {} {}".format(user_id, user_name, user_email))
            resp = self.update_request_to_okta(url, user_name, user_email)
            logging.info('update user resp code: ' + str(resp.status_code))
            logging.info('update user resp text: ' + resp.text)
            if resp.status_code != 200:
                logging.error('Updating user {} {} {} from okta has failed'.format(user_id, user_name, user_email))
                return "ERROR"
            else:
                return "SUCCESS"
        else:
            logging.info("PRINT-ONLY: Updating user {} {} {}".format(user_id, user_name, user_email))
        time.sleep(3)

    def update_okta_user_names(self):
        ids = []
        url = '/api/v1/users?limit=9999'
        while True:
            resp = self.get_request_to_okta(url)
            logging.debug('user resp: ' + resp.text)
            if resp.status_code != 200:
                logging.error('Fetching users from okta has failed')
                return "ERROR"
            else:
                try:

                    oktausrs = json.loads(resp.text)
                    for oktausr in oktausrs:
                        user_id = oktausr['id']
                        user_name = oktausr['profile']['login']
                        user_email = oktausr['profile']['email']
                        logging.debug(user_id + " " + user_name + " " + user_email)
                        if (re.search(constantsOkta.okta_user_regex, user_name)):
                            user_name = user_name.replace("yahoo", "gmail")
                            user_name = user_name.replace("-", "roche+")
                            user_email = user_email.replace("yahoo", "gmail")
                            user_email = user_email.replace("-", "roche+")
                            ret = self.update_okta_user(user_id, user_name, user_email)
                            if ret == "ERROR":
                                return "ERROR"
                            ids = ids + [user_id]

                except Exception as e:
                    logging.error('user resp json parsing error: {}'.format(e.message))

                parts = resp.headers['Link'].split(',')
                if len(parts) == 1:
                    logging.info("{} user names was updated successfully.".format(len(ids)))
                    return "SUCCESS"
                url = parts[1][len(self.okta_url) + 2: - len('; rel="next"')-1]

def processs_arguments():
    parser = argparse.ArgumentParser(description='Reference service Stack manager')

    parser.add_argument('--aws-region',
                        action='store',
                        dest='aws_region',
                        default=None,
                        help='AWS region to use for this comamnd')

    parser.add_argument('-s', '--rochestack',
                        action='store',
                        dest='target_rochestack',
                        required=True,
                        help='Name of the rochestack. Rochestack is an "instance" of a product (Set of microservices working together) like npdev100')

    parser.add_argument('--deployment_group',
                        action='store',
                        dest='deployment_group',
                        required=True,
                        help='deployment_group : deployment_group like astack')

    parser.add_argument('--print_only',
                        action='store_true',
                        dest='print_only',
                        required=False,
                        help='print_only : whether to only print and not actually update, for testing')

    args = parser.parse_args()

    return args

def load_aws_params(client, region, prefix, tenant_product, role_product):
    okta_url_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/okta.api.url', WithDecryption = True)
    okta_url = okta_url_param['Parameter']['Value']

    #okta_token_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/okta.api.token', WithDecryption = True)
    #okta_token = okta_token_param['Parameter']['Value']
    # use diff okta token for webhook to update okta change in tenant db
    okta_token = '<okta token>'

    return (okta_url, okta_token)


def updating(args):
    session = boto3.Session()
    client = boto3.client('ssm', args.aws_region)

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    if args.target_rochestack in [ 'intperf', 'appperf', 'intqa' ]:
        session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
        client = session.client('ssm')

    region = args.aws_region
    prefix = '/platform/' + args.target_rochestack + '/' + args.deployment_group

    (okta_url, okta_token) = load_aws_params(client, region, prefix,
    constantsOkta.product_name_tenant, constantsOkta.product_name_role)

    update_okta = update_users_from_okta(okta_url, okta_token,
            args.print_only)

    logging.info("before okta call")
    resp = update_okta.update_okta_user_names()
    logging.info("after okta call")

    if resp == "ERROR":
        return "ERROR"

    return "SUCCESS"


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (updating(args))

if __name__ == '__main__':
    main()
