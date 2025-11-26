import http.client
#import click
import argparse
import json
import constants

def get_access_token_admin(client_id, client_secret, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = "scope=email&client_secret=" + client_secret + "&client_id=" + client_id + "&grant_type=client_credentials"

    headers = {
        'Content-Type': "application/x-www-form-urlencoded",
        'Cache-Control': "no-cache"
    }

    conn.request("POST", "/auth/realms/patients/protocol/openid-connect/token", payload, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    json_object = json.loads(data.decode("utf-8"))
    return json_object["access_token"]

def select_client(access_token, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    conn.request("GET", "/auth/admin/realms/patients/clients", json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    return data.decode("utf-8") 

def remove_client(client_id, access_token, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    #print("DELETE " + "/auth/admin/realms/patients/clients/" + client_id + " " + str(json_input) + " " + str(headers))
    conn.request("DELETE", "/auth/admin/realms/patients/clients/" + client_id, json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))


#@click.command()
#@click.option('--keycloak-host', prompt=True, help="keycloak host")
#@click.option('--client-id', prompt=True, help='client_id for your "app"')
#@click.option('--client-secret', prompt=True, hide_input=True, help='client_secret for your "app"')

def processs_arguments():
    parser = argparse.ArgumentParser(description='Reference service Stack manager')

    parser.add_argument('--keycloak-host',
                        action='store',
                        dest='keycloak_host',
                        default=None,
                        help='keycloak host')

    parser.add_argument('--client-id',
                        action='store',
                        dest='client_id',
                        required=True,
                        help='client_id for your "app"')

    parser.add_argument('--client-secret',
                        action='store',
                        dest='client_secret',
                        required=True,
                        help='client_secret for your "app"')


    args = parser.parse_args()

    return args


def main():
    args = processs_arguments()

    access_token = get_access_token_admin(args.client_id, args.client_secret, args.keycloak_host)
    #print(access_token)

    data = select_client(access_token, args.keycloak_host)
    #print(data)

    data_obj = json.loads(data)
    for client in data_obj:
        if constants.qa_prefix in client['clientId']:
            #print(client["clientId"])

            remove_client(client["id"], access_token, args.keycloak_host)
            print("Client Removed: " + client["clientId"])

if __name__ == "__main__":
    main()

