import requests
import json
import boto3
import argparse
import constants
import logging
import re
import urllib3
import base64
import csv
from pprint import pprint

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class clean_consumer():

    def __init__(self, okta_url, okta_token, okta_clientid, print_only):
        self.okta_url = okta_url
        self.okta_token = okta_token
        self.okta_clientid = okta_clientid
        self.print_only = print_only

    def delete_request(self, url, path, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            'Authorization': token,
            'X-Navify-Tenant': xNavifyTenant
        }
        resp = requests.delete(final_url, headers = headers)
        return resp

    def post_request(self, url, path, body, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': token,
            'X-Navify-Tenant': xNavifyTenant
        }
        resp = requests.post(final_url, headers = headers, data = body)
        return resp

    def get_request(self, url, path, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            'Authorization': token,
            'X-Navify-Tenant': xNavifyTenant
        }
        resp = requests.get(final_url, headers = headers, verify=False)
        return resp

    def b64_encode(self, encodeStr):

        str_bytes = encodeStr.encode('ascii')
        str_base64 = base64.b64encode(str_bytes)
        return str_base64.decode('ascii')

    def b64_decode(self, decodeStr):

        str_bytes = decodeStr.encode('ascii')
        str_base64 = base64.b64decode(str_bytes)
        return str_base64.decode('ascii')

    def login(self, username, password, tenantAlias, rocheStack):

        path = '/api/v1/authn'
        body = '{"username": "' + username + '", "password": "' + password + '"}'
        token = 'SSWS ' + self.okta_token

        resp = self.post_request(self.okta_url, path, body, token, '')
        json_object = resp.json()
        sessionToken = json_object["sessionToken"]
        logging.debug("session token: " + sessionToken)

        oktaClientId = self.okta_clientid
        redirectUrl = 'https%3A%2F%2Fapi.' + rocheStack + '.platform.navify.com%2Fapi/v1/auth/login'
        state = '{"providerType":"okta","authreqId":null,"returnBy":"postMessage","returnTo":null,"appAlias":"platform","tenantAlias":"' + tenantAlias + '","random":"kkhl1j1chze"}'
        logging.debug("state " + state)
        state_base64 = self.b64_encode(state)

        path = '/oauth2/default/v1/authorize?client_id=' + oktaClientId + '&response_type=code&prompt=none&scope=openid+offline_access+profile&state=' + state_base64 + '&redirect_uri=' + redirectUrl + '&sessionToken=' + sessionToken
        token = 'SSWS ' + self.okta_token
        resp = self.get_request(self.okta_url, path, token, '')
        setCookie = resp.headers['Set-Cookie']
        logging.debug('setCookie: ' + setCookie)

        try:
            access_token = re.search('access_token=(.+?);', setCookie).group(1)
        except AttributeError:
            access_token = '' # apply your error handling
        logging.debug('access_token: ' + access_token)    

        token = 'Bearer ' + access_token
        return token

    def logout(self, rocheStack):

        url = 'https://api.' + rocheStack + '.platform.navify.com'
        path = '/api/v1/auth/logout'
        resp = self.get_request(url, path, '', '')
        logging.debug(resp.status_code)
       
    def listApps(self, token, xNavifyTenant, rocheStack):

        #list all apps
        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/apps"

        resp = self.get_request(url, path, token, xNavifyTenant)
        logging.debug('list apps resp: ' + resp.text)
        if resp.status_code != 200:
            logging.error('list apps has failed')
            return "ERROR"
        else:
            try:
                json_object = resp.json()
                logging.debug("app id = "+ json_object['apps'][0]['appId'])
                return json_object['apps']
            except Exception as e:
                logging.error('list apps resp json parsing error: {}'.format(e.message))


    def removeConsumer(self, token, xNavifyTenant, rocheStack, listApps):

        #loop on apps
        for i in listApps:
            if 'appAlias' not in i:
                continue
            appAlias = i['appAlias']
            logging.info("app alias " + appAlias)

            #list app consumers
            url = "https://api." + rocheStack + ".platform.navify.com"
            path = "/api/v1/apps/" + appAlias + "/consumers"

            resp = self.get_request(url, path, token, xNavifyTenant)
            logging.debug('list app consumers resp: ' + resp.text)
            if resp.status_code != 200:
                logging.error('list app consumers has failed')
                return "ERROR"
            else:
                try:
                    json_object = resp.json()
                    if len(json_object['consumers']) != 0:

                        logging.debug("consumer id = "+ json_object['consumers'][0]['uuid'])
                        for j in json_object['consumers']:
                            if j['name'].startswith(constants.qa_prefix):
                                self.deleteConsumer(token, xNavifyTenant, rocheStack, appAlias, j['uuid'], j['name'])
                except Exception as e:
                    logging.error('list app consumers resp json parsing error: {}'.format(e.message))

    def deleteConsumer(self, token, xNavifyTenant, rocheStack, appAlias, consumerId, consumerName):
        logging.info('deleting app consumer ' + appAlias + ' ' + consumerId + ' ' + consumerName)

        #delete app consumer
        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/apps/" + appAlias + "/consumers/" + consumerId

        resp = self.delete_request(url, path, token, xNavifyTenant)
        logging.info('delete app consumer resp: ' + resp.text)
        if resp.status_code != 204:
            logging.error('delete app consumer has failed')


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
                        help='print_only : whether to only print and not actually cleanup, for testing')

    args = parser.parse_args()

    return args

def load_aws_params(client, region, prefix, tenant_product, auth_product):
    okta_url_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/okta.api.url', WithDecryption = True)
    okta_url = okta_url_param['Parameter']['Value']

    okta_token_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/okta.api.token', WithDecryption = True)
    okta_token = okta_token_param['Parameter']['Value']

    okta_clientid_param = client.get_parameter(Name = prefix + '/' + auth_product + '/service.okta.client-id', WithDecryption = True)
    okta_clientid = okta_clientid_param['Parameter']['Value']

    pt_admin_password_param = client.get_parameter(Name = prefix + '/platform_utils/dataseeding.platform.account.password', WithDecryption = True)
    pt_admin_password = pt_admin_password_param['Parameter']['Value']

    return (okta_url, okta_token, okta_clientid, pt_admin_password)


def clean(args):
    session = boto3.Session()
    client = boto3.client('ssm', args.aws_region)

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    #if args.target_rochestack in [ 'intperf', 'appperf' ]:
    #   session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
    #   client = session.client('ssm')

    region = args.aws_region
    prefix = '/platform/' + args.target_rochestack + '/' + args.deployment_group

    (okta_url, okta_token, okta_clientid, pt_admin_password) = load_aws_params(client, region, prefix,
    constants.product_name_tenant, constants.product_name_auth)

    cleanConsumer = clean_consumer(okta_url, okta_token, okta_clientid, args.print_only)

    #login as platform admin
    username = 'rocheplatformuser@yahoo.com'
    #password = cleanConsumer.b64_decode('Rm91bmRhdGlvbjEhMkAzIw==')
    password = pt_admin_password
    tenantAlias = 'roche'
    token = cleanConsumer.login(username, password, tenantAlias, args.target_rochestack)
    logging.debug('token: ' + token)
    
    #removeConsumer
    listApps = cleanConsumer.listApps(token, tenantAlias, args.target_rochestack)
    if listApps != 'ERROR':
        cleanConsumer.removeConsumer(token, tenantAlias, args.target_rochestack, listApps)

    #logout
    cleanConsumer.logout(args.target_rochestack)

    return 'SUCCESS' 


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (clean(args))

if __name__ == '__main__':
    main()
