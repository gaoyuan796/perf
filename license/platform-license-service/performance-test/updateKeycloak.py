import http.client
import click
import json
import constantsKeycloak

def get_access_token_admin(client_id, client_secret, keycloak_host, realm):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = "scope=email&client_secret=" + client_secret + "&client_id=" + client_id + "&grant_type=client_credentials"

    headers = {
        'Content-Type': "application/x-www-form-urlencoded",
        'Cache-Control': "no-cache"
    }

    conn.request("POST", "/auth/realms/" + realm + "/protocol/openid-connect/token", payload, headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    json_object = json.loads(data)
    return json_object["access_token"]

def get_user(access_token, keycloak_host, realm, email):

    conn = http.client.HTTPSConnection(keycloak_host)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    conn.request("GET", "/auth/admin/realms/" + realm + "/users?email=" + email, "", headers)

    res = conn.getresponse()
    data = res.read()

    #print(data.decode("utf-8"))

    json_object = json.loads(data)
    if (len(json_object) == 1):
        return json_object[0]["id"]
    else:
        return None

def update_email(id, access_token, keycloak_host, realm, newEmail, print_only):

    conn = http.client.HTTPSConnection(keycloak_host)

    payload = {
        "email": newEmail
    }
    json_input = json.dumps(payload)

    headers = {
        'Authorization': "Bearer " + access_token,
        'Content-Type': "application/json;charset=UTF-8",
        'Cache-Control': "no-cache"
    }

    loc_path = "/auth/admin/realms/" + str(realm) + "/users/" + str(id)
    print(loc_path)
    if (print_only != 'true'):

        conn.request("PUT", loc_path, json_input, headers)

        res = conn.getresponse()
        data = res.read()

        print(data.decode("utf-8"))


@click.command()
@click.option('--keycloak-host', prompt=True, help="keycloak host")
@click.option('--client-id', prompt=True, help='client_id for your "app"')
@click.option('--client-secret', prompt=True, hide_input=True, help='client_secret for your "app"')
@click.option('--start-number', prompt=True, help='starting number in user email')
@click.option('--end-number', prompt=True, help='ending number in user email, this number is not included')
@click.option('--realm', prompt=True, help='realm: patients, navify-community')
@click.option('--print_only', prompt=True, help='print only: true, false')

def main(client_id, client_secret, keycloak_host, start_number, end_number, realm, print_only):

    access_token = get_access_token_admin(client_id, client_secret, keycloak_host, realm)
    #print(access_token)
    if (realm == 'pateints'):
        email_str = 'patient_'
    elif (realm == 'navify-community'):
        email_str = 'community_'

    total = 0
    for x in range(int(start_number), int(end_number)): 

        email = constantsKeycloak.initperf_prefix + email_str + str(x) + "@roche.com"
        id = get_user(access_token, keycloak_host, realm, email)

        if (id != None):
            print('id ' + id)
            new_email = constantsKeycloak.new_initperf_prefix + email_str + str(x) + "@gmail.com"
            update_email(id, access_token, keycloak_host, realm, new_email, print_only)
            print("Patient Updated: " + email + ' ' + new_email)
            total = total + 1

    print("Total number of user updated: " + str(total)) 

if __name__ == "__main__":
    main()

