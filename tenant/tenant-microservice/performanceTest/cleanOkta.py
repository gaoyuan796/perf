import requests
import json
import boto3
import argparse
import constants
import psycopg2
import logging

from multiprocessing import Process

PROTECTED_OKTA_GROUP_NAMES = ['Everyone', 'PLATFORM_MFA', 'a4488454-fe75-43d0-b1bd-31eec34c66bc', 'Admins', 'SuperAdmins', '6d9aee9c-a04f-4615-9d61-53d6585af519', 'cf3488b9-74b9-4e51-95ca-b456055fdb97']

class clean_database():

    def __init__(self, jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant,
            jdbc_user_role, jdbc_password_tenant, jdbc_password_role, tenant_id, tenant_alias):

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
        self.tenant_id = tenant_id
        self.tenant_alias = tenant_alias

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

    def select_tenant_aliases(self):
        tenant_aliases = []

        if self.tenant_alias is not None:
            tenant_aliases = [self.tenant_alias]
        else:

            self.open_connections()

            try:
                self.tenant_cursor.execute("SELECT alias FROM tenant")
                #WHERE name LIKE '{}%'".format(constants.qa_prefix))
                tenant_aliases = self.tenant_cursor.fetchall()
                tenant_aliases = list(map(lambda x: x[0], tenant_aliases))

            except:
                self.close_on_error()
                logging.error('Unable to select tenant aliases from tenantdb')
                return "ERROR"

            self.close_connections()

        return tenant_aliases


class delete_user_and_groups_from_okta():

    def __init__(self, okta_url, okta_token, tenant_aliases, tenant_id, user_emails):
        self.okta_url = okta_url
        self.okta_token = okta_token
        self.tenant_aliases = tenant_aliases
        self.tenant_id = tenant_id
        self.user_emails = user_emails 

    def delete_request_to_okta(self, path):
        final_url = self.okta_url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'SSWS ' + self.okta_token
        }
        resp = requests.delete(final_url, headers = headers)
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

    def get_okta_group_ids(self, tenant_aliases):
        ids = []
        aliases = []
        url = '/api/v1/groups?limit=9999'
        while True:
            resp = self.get_request_to_okta(url)
            logging.debug('group resp: ' + resp.text)
            if resp.status_code != 200:
                logging.error('Fetching groups from okta has failed')
                return "ERROR"
            else:
                try:
                    json_object = resp.json()
                    new_ids = list(map(lambda x: x['id'], filter(lambda x: x['profile']['name'] not in tenant_aliases and x['profile']['name'] not in PROTECTED_OKTA_GROUP_NAMES and (x['profile']['name'].startswith('shs') or x['profile']['name'].startswith('SHS') or x['profile']['name'].startswith('platform-app-qa')), json_object)))
                    new_aliases = list(map(lambda x: x['profile']['name'], filter(lambda x: x['profile']['name'] not in tenant_aliases and x['profile']['name'] not in PROTECTED_OKTA_GROUP_NAMES and (x['profile']['name'].startswith('shs') or x['profile']['name'].startswith('SHS') or x['profile']['name'].startswith('platform-app-qa')), json_object)))
                    ids = ids + new_ids
                    aliases = aliases + new_aliases
                except Exception as e:
                    logging.error('group resp json parsing error: {}'.format(e.message))

                parts = resp.headers['Link'].split(',')
                if len(parts) == 1:
                    logging.info("Group Names to be deleted:")
                    logging.info(aliases)
                    return ids
                url = parts[1][len(self.okta_url) + 2: - len('; rel="next"')-1]

    def delete_okta_group(self, group_id):
        url = '/api/v1/groups/' + group_id
        logging.info("Deleting group {}".format(group_id))
        resp = self.delete_request_to_okta(url)
        if resp.status_code != 204:
            logging.error('Deleting group {} from okta has failed'.format(group_id))
            return "ERROR"
        else:
            return "SUCCESS"

    def run_next_job(self, jobs):
        running_job = jobs.pop(0)
        running_job.join()
        if running_job.exitcode == 1:
            for j in jobs:
                j.terminate()
            logging.error('Terminated all running jobs')
            return "ERROR"

    def delete_okta_tenants_and_users(self):
        processes_count = 4
        jobs = []
        logging.info('Getting all okta group ids')
        okta_group_ids = self.get_okta_group_ids(self.tenant_aliases)
        logging.info('Found {} groups to delete'.format(len(okta_group_ids)))

        i = 0
        for index, group_id in enumerate(okta_group_ids):
            j = Process(target=self.delete_okta_group, args=(group_id,))
            jobs.append(j)
            i = i + 1
            j.start()
            if len(jobs) == processes_count or index > len(okta_group_ids) - processes_count:
                resp = self.run_next_job(jobs)
                if resp == "ERROR":
                    return resp

        while len(jobs) > 0:
            resp = self.run_next_job(jobs)
            if resp == "ERROR":
                return resp

        return "SUCCESS" 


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

    parser.add_argument('--tenant_id',
                        action='store',
                        dest='tenant_id',
                        required=False,
                        help='tenant_id : tenant id of tenant to be removed')

    parser.add_argument('--tenant_alias',
                        action='store',
                        dest='tenant_alias',
                        required=False,
                        help='tenant_alias : tenant alias of tenant to be removed')

    parser.add_argument('--user_emails',
                        nargs="*",
                        action='store',
                        dest='user_emails',
                        required=False,
                        help='user_emails : email of users to be removed from okta')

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


def cleaning(args):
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
    constants.product_name_tenant, constants.product_name_role)

    clean_db = clean_database(jdbc_url_tenant, jdbc_url_role, jdbc_user_tenant,
        jdbc_user_role, jdbc_password_tenant, jdbc_password_role, args.tenant_id, args.tenant_alias)

    tenant_aliases = clean_db.select_tenant_aliases()

    clean_okta = delete_user_and_groups_from_okta(okta_url, okta_token, tenant_aliases, args.tenant_id, args.user_emails)

    resp = clean_okta.delete_okta_tenants_and_users()

    if resp == "ERROR":
        return "ERROR"

    return "SUCCESS" 


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (cleaning(args))

if __name__ == '__main__':
    main()
