#!/bin/bash
UUID=$1
docker_image_name_perf="platform-app-registry"
workspace="$(pwd)"
csv_path="$workspace/AppRegistry.csv"
jmx_path="$workspace/AppRegistry.jmx"
printf "\n"
echo "workspace: "
echo $workspace

sed -i.bak "s/PROTOCOL/http/g" $csv_path
sed -i.bak "s/SERVERURL/$docker_image_name_perf/g" $csv_path
sed -i.bak "s/LOGOUTURL/api.intperf.platform.navify.com/g" $csv_path
sed -i.bak "s/PORT/8080/g" $csv_path
sed -i.bak "s/THINKMIN/1000/g" $csv_path
sed -i.bak "s/THINKTIME/3000/g" $csv_path
sed -i.bak "s/THINKAPP/3000/g" $csv_path
sed -i.bak "s/LOCALDEPENDENTAPPALIAS1/localdependentappalias1/g" $csv_path
sed -i.bak "s/LOCALDEPENDENTAPPALIAS2/localdependentappalias2/g" $csv_path
sed -i.bak "s/OKTAURL/navify-perf-platform.okta.com/g" $csv_path
sed -i.bak "s/USERNAME/rocheplatformuser@yahoo.com/g" $csv_path
sed -i.bak "s/PASSWORD/Rm91bmRhdGlvbjEhMkAzIw==/g" $csv_path
sed -i.bak "s/OKTACLIENTID/0oamfij9aTSGGMj7b356/g" $csv_path
sed -i.bak "s+REDIRECTURL+https%3A%2F%2Fapi.intperf.platform.navify.com%2Fapi%2Fv1%2Flogin+g" $csv_path
sed -i.bak "s/AP01_03_CNT/1/g" $csv_path
sed -i.bak "s/AP01_04_CNT/1/g" $csv_path
sed -i.bak "s/AP01_05_CNT/1/g" $csv_path
sed -i.bak "s/AP01_06_CNT/1/g" $csv_path
sed -i.bak "s/AP01_07_CNT/1/g" $csv_path
sed -i.bak "s/AP01_09_CNT/1/g" $csv_path
sed -i.bak "s/AP21_03_CNT/1/g" $csv_path
sed -i.bak "s/AP21_05_CNT/1/g" $csv_path
sed -i.bak "s/AP21_06_CNT/1/g" $csv_path
sed -i.bak "s/AP21_07_CNT/0/g" $csv_path
sed -i.bak "s/AP22_01_CNT/0/g" $csv_path
sed -i.bak "s/AP22_02_CNT/0/g" $csv_path
sed -i.bak "s/AP22_03_CNT/0/g" $csv_path
sed -i.bak "s/LOOPTHREAD/1/g" $csv_path
#sed -i.bak "s/XNAVIFYTENANT/roche/g" $csv_path
sed -i.bak "s/XPLATFORMKEY/Bearer eyJhbGciOiJSUzUxMiJ9.eyJpYXQiOjE1ODQ2NTAwODMsImV4cCI6MTc2NDY1MDA4MywiaXNzIjoiaHR0cHM6Ly9wbGF0Zm9ybS5uYXZpZnkuY29tIiwic3ViIjoiNDU1MjAzMTEtNWQwOC00ZDRjLTk2OWQtOTNmNGM3MjFjZDQ1IiwidGVuYW50X2lkIjoiNWY4MzVjNDItMzEwMi00ZWM4LWE3ZTctNzk3MTcyMDQ0NGY5IiwiYXBwX2FsaWFzIjoibXlhcHBhbGlhcyIsInRlbmFudF9hbGlhcyI6InRlbmFudC0wMDkiLCJyb2xlcyI6WyJwbGF0Zm9ybUFkbWluIl0sImNsYWltcyI6WyJyZWFkVXNlclJvbGVzIiwiZGVsZXRlRXZlbnRzIiwic3Vic2NyaWJlVG9BcHBzIiwicmVhZEFkbWluVXNlciIsImFzc2lnblVzZXJSb2xlcyIsInJlYWRUZW5hbnRzIiwicmVhZEFwcHNTdWJzY3JpcHRpb25zIiwidXBkYXRlVGVuYW50IiwicmVhZFNhbXBsZURhdGEiLCJ1cGRhdGVBcHBzIiwiY3JlYXRlRXZlbnRzIiwiZGVsZXRlQ29uc3VtZXIiLCJyZWFkQWRtaW5Vc2VycyIsInJlYWRFdmVudHNCeUFwcElkIiwicmVhZEFwcCIsImRlbGV0ZUFsbFVzZXJSb2xlcyIsImNyZWF0ZUFkbWluVXNlcnMiLCJ1bnN1YnNjcmliZUZyb21BcHBzIiwiZGVsZXRlQXBwcyIsInVwZGF0ZUFkbWluVXNlciIsImNyZWF0ZUFwcHMiLCJhZGRDb25zdW1lciIsImNyZWF0ZVRlbmFudHMiLCJkZWxldGVVc2VyUm9sZXMiLCJ1cGRhdGVFdmVudHMiLCJyZWFkQXBwcyIsInJlYWRTY2hlbWEiLCJyZWFkRXZlbnRzIiwicmVhZFRlbmFudCIsImRlcGxveUFwcHMiXSwidGVuYW50X2NvbmYiOnsibGljZW5zZUtleSI6ImktYW0tYS1saWNlbnNlLWtleSIsImF1ZGl0aW5nIjoidHJ1ZSJ9fQ.Biw0TDlWDtwciNtqy3RSs0LY_ePLAtummQD_ed2hub8YwYktDRZuB6CRK50sN1ckt-zHE-4U09tL9CEAp58_hAYIuhmb8hRBi4VX-ZNAzFq-pMX5YG8o1XR_aujtua4GleJeM3FEtAMM6PXowr8E4nw1thC8pNKC0EV1XzB7l7PuepwpyDS70i6480nI_Te6BaTUJP1xNZlF6A_VuyeGyFUbDrsaeQJS2HToIFQoIVMqnFoQN8IGdQPsuw197-DK51i2Am5LLA5pIc2VWegqCmAu3Fa3NqzEkV9ime4c6ZuMlZ5FCwR38tx8orJpeRjSO33CXzhtJ-HCOGi3hlydug/g" $csv_path
sed -i.bak "s/PATH/\/platform-app-registry\/api\/v1/g" $csv_path
sed -i.bak "s/P2ATH/\/platform-app-registry\/api\/v2/g" $csv_path
#source $workspace/authToken.sh
printf "\n"
echo "AppRegistry.csv: "
cat $csv_path

sed -i.bak "s/RMAPP/false/g" $jmx_path
sed -i.bak "s/LOGINOUT/false/g" $jmx_path
sed -i.bak "s/OIDCTEST/false/g" $jmx_path
sed -i.bak "s/KEYCLOAKTEST/false/g" $jmx_path

docker run --net ${UUID}_platform-app-registry-net --rm -v ${PWD}:${PWD} -w ${PWD} justb4/jmeter:5.3 -n -t AppRegistry.jmx

printf "\n"
echo "======== jmeter.log ========"
cat jmeter.log

printf "\n"
echo "======== kpi.jtl ========"
cat kpi.jtl

printf "\n"
echo "======== error.log ========"
cat error.jtl

