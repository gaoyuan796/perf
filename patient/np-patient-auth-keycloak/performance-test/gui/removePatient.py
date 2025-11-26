import http.client
import click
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

def select_user(access_token, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    conn.request("GET", "/auth/admin/realms/patients/users?max=1000&search=" + constants.email_prefix, json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    return data.decode("utf-8") 

def remove_user(user_id, access_token, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    #print("DELETE " + "/auth/admin/realms/patients/users/" + user_id + " " + str(json_input) + " " + str(headers))
    conn.request("DELETE", "/auth/admin/realms/patients/users/" + user_id, json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))


@click.command()
@click.option('--keycloak-host', prompt=True, help="keycloak host")
@click.option('--client-id', prompt=True, help='client_id for your "app"')
@click.option('--client-secret', prompt=True, hide_input=True, help='client_secret for your "app"')

def main(client_id, client_secret, keycloak_host):

    access_token = get_access_token_admin(client_id, client_secret, keycloak_host)
    #print(access_token)

    data = select_user(access_token, keycloak_host)
    #print(data)

    data_obj = json.loads(data)
    for user in data_obj:
        if "+" in user['email']:
            #print(user["id"])

            remove_user(user["id"], access_token, keycloak_host)
            print("Patient Removed: " + user["email"])

if __name__ == "__main__":
    main()

