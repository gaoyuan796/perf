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

    conn.request("POST", "/auth/realms/navify-community/protocol/openid-connect/token", payload, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    json_object = json.loads(data)
    return json_object["access_token"]

def create_user(access_token, keycloak_host, email, firstName, lastName):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
        "enabled": "true",
        "attributes": {},
        "emailVerified": "true",
        "email": email,
        "firstName": firstName,
        "lastName": lastName 
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    conn.request("POST", "/auth/admin/realms/navify-community/users", json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print("create user:" + data.decode("utf-8"))

    return res.getheader('location')

def reset_password(location, access_token, keycloak_host):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
        "type": "password",
        "value": "Foundation1!2@3#",
        "temporary": "false"
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    loc_path = location[len(keycloak_host) + 8:] + "/reset-password"
    #print(loc_path)
    conn.request("PUT", loc_path, json_input, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))


@click.command()
@click.option('--keycloak-host', prompt=True, help="keycloak host")
@click.option('--client-id', prompt=True, help='client_id for your "app"')
@click.option('--client-secret', prompt=True, hide_input=True, help='client_secret for your "app"')
@click.option('--start-number', prompt=True, help='starting number in community email')
@click.option('--end-number', prompt=True, help='ending number in community email, this number is not included')

def main(client_id, client_secret, keycloak_host, start_number, end_number):

    access_token = get_access_token_admin(client_id, client_secret, keycloak_host)
    #print(access_token)

    for x in range(int(start_number), int(end_number)): 

        community_email = constants.initperf_prefix + "community_" + str(x) + "@roche.com"
        location = create_user(access_token, keycloak_host, community_email, "Community", "User" + str(x))
        #print(location)

        reset_password(location, access_token, keycloak_host)
        print("Community Created: " + community_email)

if __name__ == "__main__":
    main()

