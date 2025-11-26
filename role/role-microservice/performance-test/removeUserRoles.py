import boto3
import argparse
import psycopg2
import logging
import datetime
import sys

from multiprocessing import Process

class clean_database():

    def __init__(self, jdbc_url_role, jdbc_user_role, jdbc_password_role):

        role_url_parts = jdbc_url_role.split(':')

        self.jdbc_url_role = role_url_parts[2][2:]
        self.jdbc_port_role = role_url_parts[3][:4]
        self.jdbc_user_role = jdbc_user_role
        self.jdbc_password_role = jdbc_password_role

        # To run locally, uncomment the following lines below and open up your tunnels
        #self.jdbc_url_role = "localhost"
        #self.jdbc_port_role = "5443"

    def open_connections(self):        

        logging.debug('jdbc_url_role: ' + self.jdbc_url_role)
        logging.debug('jdbc_user_role: ' + self.jdbc_user_role)
        logging.debug('jdbc_port_role: ' + self.jdbc_port_role)
        logging.debug('jdbc_password_role: ' + self.jdbc_password_role)

        self.role_connection = psycopg2.connect(("""
                           dbname='roledb'
                           host='{}'
                           user='{}'
                           port='{}'
                           password='{}'""").format(self.jdbc_url_role,
                            self.jdbc_user_role, self.jdbc_port_role, 
                            self.jdbc_password_role))

        self.role_cursor = self.role_connection.cursor()

    def close_connections(self):
        self.role_connection.commit()
        self.role_cursor.close()

    def close_on_error(self):
        self.role_connection.rollback()
        self.role_cursor.close()

    def clean_app_role_dependency_db(self):

        self.open_connections()

        try:

            logging.info("delete from app_role_dependency where role_uuid in (select uuid from app_role where app_alias like 'platform-app-qa-%')")
            self.role_cursor.execute("delete from app_role_dependency where role_uuid in (select uuid from app_role where app_alias like 'platform-app-qa-%')")
            logging.info("deleted app role dependency count: {}".format(self.role_cursor.rowcount))

            logging.info("delect from app_role where app_alias like 'platform-app-qa-%'")
            self.role_cursor.execute("delete from app_role where app_alias like 'platform-app-qa-%'")
            logging.info("deleted app role count: {}".format(self.role_cursor.rowcount))

        except Exception as e:
           self.close_on_error()
           logging.error('Unable to delete app_role, app_role_dependency entities from roledb: ' + e)
           return "ERROR"

        finally:
            self.close_connections()
            logging.info("DELETED app role and app role dependencies!")
            return "SUCCESS"

    def clean_user_roles_db(self, tenant_uuid, app_uuid):

        self.open_connections()

        try:

            logging.info("SELECT uuid FROM app_role WHERE app_uuid = '" + app_uuid + "'")
            self.role_cursor.execute("SELECT uuid FROM app_role WHERE app_uuid = '" + app_uuid + "'")
            rows = self.role_cursor.fetchall()
            logging.info("select count: {}".format(self.role_cursor.rowcount))

            for row in rows:

                logging.info(row)
                uuid = row[0]
                logging.info("DELETE FROM user_role_membership WHERE role_uuid = '" + uuid + "' and tenant_user_uuid not in (select uuid from tenant_user where tenant_uuid = '" + tenant_uuid + "')")
                self.role_cursor.execute("DELETE FROM user_role_membership WHERE role_uuid = '" + uuid + "' and tenant_user_uuid not in (select uuid from tenant_user where tenant_uuid = '" + tenant_uuid + "')")
                logging.info("deleted user role membership count: {}".format(self.role_cursor.rowcount))

        except Exception as e:
           self.close_on_error()
           logging.error('Unable to delete user_role_membership entities from roledb: ' + e)
           return "ERROR"

        finally:
            self.close_connections()
            logging.info("DELETED user role membership!")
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

    parser.add_argument('--tenant_uuid',
                        action='store',
                        dest='tenant_uuid',
                        required=True,
                        help='tenant_uuid : Tenant Id')

    parser.add_argument('--app_uuid',
                        action='store',
                        dest='app_uuid',
                        required=True,
                        help='app_uuid : App Id')

    args = parser.parse_args()


    return args

def load_aws_params(client, region, prefix, role_product):

    print('spring.datasource.url path in parame store: ' + prefix + '/' + role_product + '/spring.datasource.url')
    jdbc_url_param_role = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.url', WithDecryption = True)
    jdbc_url_role = jdbc_url_param_role['Parameter']['Value']

    jdbc_user_role_param = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.username', WithDecryption = True)
    jdbc_user_role = jdbc_user_role_param['Parameter']['Value']

    jdbc_password_role_param = client.get_parameter(Name = prefix + '/' + role_product + '/spring.datasource.password', WithDecryption = True)
    jdbc_password_role = jdbc_password_role_param['Parameter']['Value']

    return (jdbc_url_role, jdbc_user_role, jdbc_password_role)


def cleaning(args):
    session = boto3.Session()
    client = boto3.client('ssm', args.aws_region)
    region = args.aws_region
    prefix = '/platform/' + args.target_rochestack + '/' + args.deployment_group

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    #if args.target_rochestack in [ 'navifyperf', 'intperf', 'npappperf', 'appperf' ]:
    #    session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
    #    client = session.client('ssm')

    (jdbc_url_role, jdbc_user_role, jdbc_password_role) = load_aws_params(client, region, prefix,
    'platform-role')

    clean_db = clean_database(jdbc_url_role, jdbc_user_role, jdbc_password_role)

    clean_db.clean_app_role_dependency_db()

    return clean_db.clean_user_roles_db(args.tenant_uuid, args.app_uuid)


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (cleaning(args))

if __name__ == '__main__':
    main()
