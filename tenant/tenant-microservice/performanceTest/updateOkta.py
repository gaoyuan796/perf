import requests
import json
import boto3
import argparse
import constantsOkta
import psycopg2
import logging
import re

from multiprocessing import Process

class update_database():

    def __init__(self, jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant,
                 jdbc_user_role, jdbc_password_tenant, jdbc_password_role,
                 print_only):

        tenant_url_parts = jdbc_url_tenant.split(':')
        role_url_parts = jdbc_url_role.split(':')

        self.jdbc_url_tenant = tenant_url_parts[2][2:]
        self.jdbc_port_tenant = tenant_url_parts[3][:4]
        self.jdbc_url_role = role_url_parts[2][2:]
        self.jdbc_port_role = role_url_parts[3][:4]
        self.jdbc_user_tenant = jdbc_user_tenant
        self.jdbc_user_role = jdbc_user_role
        self.jdbc_password_tenant = jdbc_password_tenant
        self.jdbc_password_role = jdbc_password_role
        self.print_only = print_only

        # To run locally, uncomment the following lines below and open up your tunnels
        self.jdbc_url_role = "localhost"
        self.jdbc_url_tenant = "localhost"
        self.jdbc_port_role = "5443"
        self.jdbc_port_tenant = "5442"

    def open_connections(self):        
        self.tenant_connection = psycopg2.connect(("""
                           dbname='tenantdb'
                           host='{}'
                           user='{}'
                           port='{}'
                           password='{}'""").format(self.jdbc_url_tenant,
                            self.jdbc_user_tenant, self.jdbc_port_tenant, 
                            self.jdbc_password_tenant))

        self.role_connection = psycopg2.connect(("""
                           dbname='roledb'
                           host='{}'
                           user='{}'
                           port='{}'
                           password='{}'""").format(self.jdbc_url_role,
                            self.jdbc_user_role, self.jdbc_port_role, 
                            self.jdbc_password_role))

        self.tenant_cursor = self.tenant_connection.cursor()
        self.role_cursor = self.role_connection.cursor()

    def close_connections(self):
        self.tenant_connection.commit()
        self.role_connection.commit()
        self.tenant_cursor.close()
        self.role_cursor.close()

    def close_on_error(self):
        self.tenant_connection.rollback()
        self.role_connection.rollback()
        self.tenant_cursor.close()
        self.role_cursor.close()

    def update_tenant_aliases(self):

        self.open_connections()

        try:
            logging.info("UPDATE tenant SET alias = replace(alias, 'SHS', 'shs') WHERE alias SIMILAR TO '{}'".format(constantsOkta.qa_regex_cap))
            logging.info("UPDATE tenant SET alias = replace(alias, '.', '-') WHERE alias SIMILAR TO '{}'".format(constantsOkta.qa_regex))
            if not self.print_only:
                self.tenant_cursor.execute("UPDATE tenant SET alias = replace(alias, 'SHS', 'shs') WHERE alias SIMILAR TO '{}'".format(constantsOkta.qa_regex_cap))
                self.tenant_cursor.execute("UPDATE tenant SET alias = replace(alias, '.', '-') WHERE alias SIMILAR TO '{}'".format(constantsOkta.qa_regex))
                logging.info("updated tenant alias successfully.")

        except:
            self.close_on_error()
            logging.error('Unable to update tenant aliases from tenantdb')
            return "ERROR"

        self.close_connections()

        return "SUCCESS" 

    def update_tenant_aliases_in_role(self):

        self.open_connections()

        try:
            logging.info("UPDATE user_roles SET tenant_alias = replace(tenant_alias, 'SHS', 'shs') WHERE tenant_alias SIMILAR TO '{}'".format(constantsOkta.qa_regex_cap))
            logging.info("UPDATE user_roles SET tenant_alias = replace(tenant_alias, '.', '-') WHERE tenant_alias SIMILAR TO '{}'".format(constantsOkta.qa_regex))
            if not self.print_only:
                self.role_cursor.execute("UPDATE user_roles SET tenant_alias = replace(tenant_alias, 'SHS', 'shs') WHERE tenant_alias SIMILAR TO '{}'".format(constantsOkta.qa_regex_cap))
                self.role_cursor.execute("UPDATE user_roles SET tenant_alias = replace(tenant_alias, '.', '-') WHERE tenant_alias SIMILAR TO '{}'".format(constantsOkta.qa_regex))
                logging.info("updated tenant alias in roledb successfully.")

        except:
            self.close_on_error()
            logging.error('Unable to update tenant aliases from roledb')
            return "ERROR"

        self.close_connections()

        return "SUCCESS" 

class update_groups_from_okta():

    def __init__(self, okta_url, okta_token, print_only):
        self.okta_url = okta_url
        self.okta_token = okta_token
        self.print_only = print_only

    def update_request_to_okta(self, path, group_name):
        final_url = self.okta_url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'SSWS ' + self.okta_token
        }
        data = json.dumps({
            'profile': {    
                'name': group_name,
                'description': ''
            }
        })        
        resp = requests.put(final_url, headers = headers, data = data)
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

    def update_okta_group(self, group_id, group_name):
        url = '/api/v1/groups/' + group_id
        if not self.print_only:
            logging.info("Updating group {} {}".format(group_id, group_name))
            resp = self.update_request_to_okta(url, group_name)
            logging.debug('update group resp code: ' + str(resp.status_code))
            logging.debug('update group resp text: ' + resp.text)
            if resp.status_code != 200:
                logging.error('Updating group {} {} from okta has failed'.format(group_id, group_name))
                return "ERROR"
            else:
                return "SUCCESS"
        else:
            logging.info("PRINT-ONLY: Updating group {} {}".format(group_id, group_name))

    def update_okta_group_names(self):
        ids = []
        url = '/api/v1/groups?limit=9999'
        while True:
            resp = self.get_request_to_okta(url)
            logging.debug('group resp: ' + resp.text)
            if resp.status_code != 200:
                logging.error('Fetching groups from okta has failed')
                return "ERROR"
            else:
                try:

                    oktagrps = json.loads(resp.text)
                    for oktagrp in oktagrps:
                        group_id = oktagrp['id']
                        group_name = oktagrp['profile']['name']
                        logging.debug(group_id + " " + group_name)
                        if (re.search(constantsOkta.okta_regex, group_name)):
                            group_name = group_name.replace("SHS", "shs")
                            group_name = group_name.replace(".", "-")
                            ret = self.update_okta_group(group_id, group_name)
                            if ret == "ERROR":
                                return "ERROR"
                            ids = ids + [group_id]

                except Exception as e:
                    logging.error('group resp json parsing error: {}'.format(e.message))

                parts = resp.headers['Link'].split(',')
                if len(parts) == 1:
                    logging.info("{} group names was updated successfully.".format(len(ids)))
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

    okta_token_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/okta.api.token', WithDecryption = True)
    okta_token = okta_token_param['Parameter']['Value']

    jdbc_url_param_tenant = client.get_parameter(Name = prefix + '/' + tenant_product + '/spring.datasource.url', WithDecryption = True)
    jdbc_url_tenant = jdbc_url_param_tenant['Parameter']['Value']

    jdbc_url_param_role = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.url', WithDecryption = True)
    jdbc_url_role = jdbc_url_param_role['Parameter']['Value']

    jdbc_user_tenant_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/spring.datasource.username', WithDecryption = True)
    jdbc_user_tenant = jdbc_user_tenant_param['Parameter']['Value']

    jdbc_user_param_role = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.username', WithDecryption = True)
    jdbc_user_role = jdbc_user_param_role['Parameter']['Value']

    jdbc_password_tenant_param = client.get_parameter(Name = prefix + '/' + tenant_product + '/spring.datasource.password', WithDecryption = True)
    jdbc_password_tenant = jdbc_password_tenant_param['Parameter']['Value']

    jdbc_password_role_param = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.password', WithDecryption = True)
    jdbc_password_role = jdbc_password_role_param['Parameter']['Value']

    return (jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant, jdbc_user_role,
            jdbc_password_tenant, jdbc_password_role, okta_url, okta_token)


def updating(args):
    session = boto3.Session()
    client = boto3.client('ssm', args.aws_region)

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    if args.target_rochestack in [ 'navifyperf', 'intperf', 'npappperf', 'appperf' ]:
        session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
        client = session.client('ssm')

    region = args.aws_region
    prefix = '/platform/' + args.target_rochestack + '/' + args.deployment_group

    (jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant, jdbc_user_role,
    jdbc_password_tenant, jdbc_password_role, okta_url, okta_token) = load_aws_params(client, region, prefix,
    constantsOkta.product_name_tenant, constantsOkta.product_name_role)

    update_db = update_database(jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant,
        jdbc_user_role, jdbc_password_tenant, jdbc_password_role,
        args.print_only)

    update_okta = update_groups_from_okta(okta_url, okta_token,
            args.print_only)

    resp = update_okta.update_okta_group_names()

    if resp == "ERROR":
        return "ERROR"

    update_db.update_tenant_aliases()
    update_db.update_tenant_aliases_in_role()

    return "SUCCESS"


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (updating(args))

if __name__ == '__main__':
    main()
