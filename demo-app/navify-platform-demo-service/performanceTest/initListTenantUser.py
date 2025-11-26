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
import random
from pprint import pprint
from datetime import datetime

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class perf_data_seeding():

    def __init__(self, okta_url, okta_token, okta_clientid, print_only):
        self.okta_url = okta_url
        self.okta_token = okta_token
        self.okta_clientid = okta_clientid
        self.print_only = print_only

    def delete_request(self, url, path, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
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
        #logging.info('final_url ' + final_url)
        #logging.info('body ' + body)
        resp = requests.post(final_url, headers = headers, data = body)
        return resp

    def put_request(self, url, path, body, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            #'Accept': 'application/json',
            'Authorization': token,
            'X-Navify-Tenant': xNavifyTenant
        }
        #logging.info('final_url ' + final_url)
        #logging.info('body ' + body)
        resp = requests.put(final_url, headers = headers, data = body)
        return resp

    def get_request(self, url, path, token, xNavifyTenant):
        final_url = url + path
        headers = {
            'Content-Type': 'application/json',
            #'Accept': 'application/json',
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

    def login(self, username, password, tenantAlias, rocheStack, appAlias):

        path = '/api/v1/authn'
        body = '{"username": "' + username + '", "password": "' + password + '"}'
        token = 'SSWS ' + self.okta_token

        resp = self.post_request(self.okta_url, path, body, token, '')
        logging.info('login resp: ' + resp.text)
        json_object = resp.json()
        sessionToken = json_object["sessionToken"]
        logging.debug("session token: " + sessionToken)

        oktaClientId = self.okta_clientid
        redirectUrl = 'https%3A%2F%2Fapi.' + rocheStack + '.platform.navify.com%2Fapi/v1/auth/login'
        state = '{"providerType":"okta","authreqId":null,"returnBy":"postMessage","returnTo":null,"appAlias":"' + appAlias + '","tenantAlias":"' + tenantAlias + '","random":"kkhl1j1chze"}'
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
       
    def assignRole(self, token, xNavifyTenant, rocheStack, tenantId, appId, userId, print_only):

        #get role
        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/apps/" + appId + "/users/" + userId + "/roles"

        resp = self.get_request(url, path, token, xNavifyTenant)
        logging.debug('get role resp: ' + resp.text + ' ' + appId)
        if resp.status_code != 200:
            logging.error('get role ' + userId + ' has failed')
            try: 
                if resp.json()['description'] != 'Resource not found':
                    return
            except Exception as e:
                logging.error('get role ' + userId + ' resp json parsing error: {}'.format(e.message))
                return
        else:
            try:
                json_object = resp.json()
                logging.debug("get role succeed user_id = "+ json_object['userId'])
                userRoles = json_object['roles']
                if 'stringRolesName' in userRoles:
                    return
            except Exception as e:
                logging.error('get role ' + userId + ' resp json parsing error: {}'.format(e.message))
                return

        #assign role
        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/apps/" + appId + "/users/" + userId + "/roles/stringRolesName"
        body = '''{
            }'''

        if print_only:
            logging.info("PRINT ONLY assign role: " + url + path)
        else:
            resp = self.post_request(url, path, body, token, xNavifyTenant)
            logging.info('role assign resp: ' + resp.text + ' ' + appId)
            if resp.status_code != 201:
                logging.error('role assign ' + userId + ' has failed')
            else:
                try:
                    json_object = resp.json()
                    logging.debug("role assign succeed user_id = "+ json_object['userId'])
                except Exception as e:
                    logging.error('role assign ' + userId + ' resp json parsing error: {}'.format(e.message))
        
    def listAllTenants(self, token, tenantAlias, rocheStack):
        
        #list all tenants
        logging.debug('list all tenants')

        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/search/tenants?searchBy=name"
        body = '''{
                "values":["initperf-"]
            }'''

        resp = self.post_request(url, path, body, token, tenantAlias)
        if resp.status_code != 200:
            logging.info('################################# list all tenants resp: ' + resp.text)
            logging.error('################################# list all tenants has failed')
        else:
            logging.debug('list all tenants resp: ' + resp.text)
            logging.debug('list all tenants has succeeded')
            try:
                json_object = resp.json()
                logging.debug("tenant name = "+ json_object['tenants'][0]['name'])
                return json_object['tenants']
            except Exception as e:
                logging.error('get all tenants resp json parsing error: {}'.format(e.message))


    def listTenantAdmins(self, token, tenantAlias, rocheStack, tenantId):
        
        #list all tenant admins
        logging.debug('list all tenant admins')

        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/admin-users"

        resp = self.get_request(url, path, token, tenantAlias)
        if resp.status_code != 200:
            logging.info('################################# list all tenant admins resp: ' + resp.text)
            logging.error('################################# list all tenant admins has failed')
        else:
            logging.debug('list all tenant admins resp: ' + resp.text)
            logging.debug('list all tenant admins has succeeded')
            try:
                json_object = resp.json()
                if len(json_object['users']) > 0:
                    logging.debug("tenant admin name = "+ json_object['users'][0]['firstName'])
                    return json_object['users']
            except Exception as e:
                logging.error('get all tenant admins resp json parsing error: {}'.format(e.message))

    def listTenantUsers(self, token, tenantAlias, rocheStack, tenantId):
        
        #list all tenant users
        logging.debug('list all tenant users')

        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/users"

        resp = self.get_request(url, path, token, tenantAlias)
        if resp.status_code != 200:
            logging.info('################################# list all tenant users resp: ' + resp.text)
            logging.error('################################# list all tenant users has failed')
        else:
            logging.debug('list all tenant users resp: ' + resp.text)
            logging.debug('list all tenant users has succeeded')
            try:
                json_object = resp.json()
                if len(json_object['users']) > 0:
                    logging.debug("tenant user name = "+ json_object['users'][0]['firstName'])
                    return json_object['users']
            except Exception as e:
                logging.error('get all tenant users resp json parsing error: {}'.format(e.message))

    def listTenantApps(self, token, tenantAlias, rocheStack, tenantId):
        
        #list all tenant apps
        logging.debug('list all tenant apps')

        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/apps"

        resp = self.get_request(url, path, token, tenantAlias)
        if resp.status_code != 200:
            logging.info('################################# list all tenant apps resp: ' + resp.text)
            logging.error('################################# list all tenant apps has failed')
        else:
            logging.debug('list all tenant apps resp: ' + resp.text)
            logging.debug('list all tenant apps has succeeded')
            try:
                json_object = resp.json()
                if len(json_object['apps']) > 0:
                    logging.debug("tenant app name = "+ json_object['apps'][0]['name'])
                    return json_object['apps']
            except Exception as e:
                logging.error('get all tenant apps resp json parsing error: {}'.format(e.message))

    def subscribeTenantApp(self, token, tenantAlias, rocheStack, tenantId, appId, print_only):
        
        #subscribe tenant app
        logging.info('subscribe tenant app ' + tenantId + ' ' + appId)

        url = "https://api." + rocheStack + ".platform.navify.com"
        path = "/api/v1/tenants/" + tenantId + "/apps/" + appId
        body = '''{
            }'''

        if print_only:
            logging.info("PRINT ONLY subscribe app " + url + path)
        else:
            resp = self.post_request(url, path, body, token, tenantAlias)
            if resp.status_code != 204:
                logging.info('################################# subscribe tenant app resp: ' + resp.text)
                logging.error('################################# subscribe tenant app has failed')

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

    return (okta_url, okta_token, okta_clientid)


def seeding(args):
    session = boto3.Session()
    client = boto3.client('ssm', args.aws_region)

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    if args.target_rochestack in [ 'intperf', 'appperf', 'intqa', 'intdev' ]:
       session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
       client = session.client('ssm')

    region = args.aws_region
    prefix = '/platform/' + args.target_rochestack + '/' + args.deployment_group

    (okta_url, okta_token, okta_clientid) = load_aws_params(client, region, prefix,
    constants.product_name_tenant, constants.product_name_auth)

    perfDataSeeding = perf_data_seeding(okta_url, okta_token, okta_clientid, args.print_only)

    #login as platform admin
    username = 'rocheplatformuser@yahoo.com'
    password = '<platform admin password>'
    tenantAlias = 'roche'
    appAlias = 'platform'
    token = perfDataSeeding.login(username, password, tenantAlias, args.target_rochestack, appAlias)
    logging.debug('token: ' + token)
   
    #login as tenant admin
    usernameT = 'tenantadminperftest@yahoo.com'
    passwordT = '<tenant admin password>'
    tokenT = perfDataSeeding.login(usernameT, passwordT, '', args.target_rochestack, '')
    logging.debug('tokenT: ' + tokenT)

    #list tenant user
    logging.info('list tenant user ...')

    if args.target_rochestack == 'intperf':
        tenantPerfTestAlias = 'shs20190604160903-742'
        appId = '7a8a941c-74e8-432e-b23c-b6f3e275e7c8'
        cdsAppId = '0d79d8cf-6eb2-4ee8-9b0b-2adb000c9b24'
        fhirAppId = '42461787-34d1-4ffc-bd31-a31b1e338fe4'
    elif args.target_rochestack == 'appperf':
        tenantPerfTestAlias = 'shs20190829160601071'
        appId = 'afc1a5b2-75ec-460c-b074-392f8dc36c25'
        cdsAppId = 'ee1d2f87-b339-483b-bcb9-f1d116a4c22c'
        fhirAppId = 'be1dd63c-b910-44d3-b5b0-9071f3bff5d8'

    with open('../environments/' + args.target_rochestack + '/list-params/listTenantUser.csv', newline='') as file:
        reader = csv.reader(file)
        res = list(map(tuple, reader))

    listExistTenants = []
    for j in res:
        logging.debug('tenant_alias ' + j[1])

        alias = j[1] 
        listExistTenants.append(alias)

    listExistTenants.append(tenantPerfTestAlias)

    #list all tenants
    listAllTenants = perfDataSeeding.listAllTenants(token, tenantAlias, args.target_rochestack)

    for i in listAllTenants:
        tnAlias = i['alias'] 
        if (tnAlias.startswith('shs')) and (not (tnAlias in listExistTenants)): 
            logging.debug("tnId: " + i['uuid'] + " tnAlias: " + i['alias'])
            tnId = i['uuid']

            #subscribe tenant apps
            perfDataSeeding.subscribeTenantApp(token, tenantAlias, args.target_rochestack, tnId, cdsAppId, args.print_only)
            perfDataSeeding.subscribeTenantApp(token, tenantAlias, args.target_rochestack, tnId, fhirAppId, args.print_only)

            #list tenant apps
            listTenantApps = perfDataSeeding.listTenantApps(token, tenantAlias, args.target_rochestack, tnId)

            if len(listTenantApps) < 30:
                continue;
            cnt = 0
            while True:
                appIdx = random.randint(0, 29)
                app = listTenantApps[appIdx]
                tnAppId = app['appUuid']
                tnAppAlias = app['alias']
                logging.debug("tnAppId: " + tnAppId + " tnAppAlias: " + tnAppAlias)
                if tnAppAlias.startswith("initperf-"):
                    break;
                cnt = cnt + 1
                if cnt == 30:
                    continue;

            #list tenant admins
            listTenantAdmins = perfDataSeeding.listTenantAdmins(token, tenantAlias, args.target_rochestack, tnId)
            if listTenantAdmins is None:
                continue
            for k in listTenantAdmins:
                logging.debug("tnAdmin email: " + k['userEmail'])
                tnAdminEmail = k['userEmail']
                if tnAdminEmail.startswith('initperfroche+'):
                    break;
           
            #list tenant users
            listTenantUsers = perfDataSeeding.listTenantUsers(tokenT, tnAlias, args.target_rochestack, tnId)
            if listTenantUsers is None:
                continue
            cnt = 0
            for l in listTenantUsers:
                logging.debug("user email: " + l['userEmail'])
                tnUserEmail = l['userEmail']
                if tnUserEmail.startswith('initperfroche+tenantuser'):
                    cnt = cnt + 1
                    if cnt == 1:
                        tnUserId1 = l['userUuid']
                        tnUserExtId1 = l['externalId']
                        logging.debug("tnUserId1: " + tnUserId1 + " tnUserExtId1: " + tnUserExtId1)
                    if cnt == 2:
                        tnUserId2 = l['userUuid']
                        tnUserEmail2 = l['userEmail']
                        logging.debug("tnUserId2: " + tnUserId2 + " tnUserEmail2: " + tnUserEmail2)
                        break; 
            if cnt < 2:
                continue
         
            #role assignment
            perfDataSeeding.assignRole(tokenT, tnAlias, args.target_rochestack, tnId, tnAppId, tnUserId1, args.print_only) 
            perfDataSeeding.assignRole(tokenT, tnAlias, args.target_rochestack, tnId, appId, tnUserId2, args.print_only) 

            tnNew = tnId + "," + tnAlias + "," + tnUserId1 + "," + tnUserExtId1 + "," + tnAdminEmail + "," + tnAppId + "," + tnUserEmail2
            logging.info("#### append: " + tnNew)
            # Appending to file
            with open('../environments/' + args.target_rochestack + '/list-params/listTenantUser.csv', 'a') as file1:
                file1.write(tnNew + "\n")

    #logout
    perfDataSeeding.logout(args.target_rochestack)

    return 'SUCCESS' 


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (seeding(args))

if __name__ == '__main__':
    main()
