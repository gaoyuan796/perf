#!/bin/bash

docker_image_name_perf="platform-auth-service"
workspace="$(pwd)"
csv_path="$workspace/AuthService.csv"
jmx_path="$workspace/AuthService.jmx"
printf "\n"
echo "workspace: "
echo $workspace

sed -i.bak "s/PROTOCOL/http/g" $csv_path
sed -i.bak "s/SERVERURL/$docker_image_name_perf/g" $csv_path
sed -i.bak "s/LOGOUTURL/api.intperf.platform.navify.com/g" $csv_path
sed -i.bak "s/PORT/8080/g" $csv_path
sed -i.bak "s/THINKMIN/1000/g" $csv_path
sed -i.bak "s/THINKTIME/3000/g" $csv_path
sed -i.bak "s/APPID/app1234/g" $csv_path
sed -i.bak "s/XNAVIFYTENANT/tenant-009/g" $csv_path
sed -i.bak "s/PATH/\/platform-auth-service/g" $csv_path
sed -i.bak "s/OKTAURL/navify-perf-platform.okta.com/g" $csv_path
sed -i.bak "s/PASSWORD/Rm91bmRhdGlvbjEhMkAzIw==/g" $csv_path
sed -i.bak "s/OKTACLIENTID/0oamfij9aTSGGMj7b356/g" $csv_path
sed -i.bak "s+REDIRECTURL+https%3A%2F%2Fapi.intperf.platform.navify.com%2Fapi/v1/login+g" $csv_path
sed -i.bak "s/AU01_01_CNT/0/g" $csv_path
sed -i.bak "s/AU01_02_CNT/1/g" $csv_path
sed -i.bak "s/AU01_03_CNT/0/g" $csv_path
sed -i.bak "s/LOOPTHREAD/1/g" $csv_path

#source $workspace/authToken.sh
printf "\n"
echo "AuthService.csv: "
cat $csv_path

sed -i.bak "s/LOGINOUT/false/g" $jmx_path

docker run --link $docker_image_name_perf:$docker_image_name_perf --net docker_default --rm -v ${PWD}:${PWD} -w ${PWD} justb4/jmeter:5.3 -n -t AuthService.jmx

printf "\n"
echo "======== jmeter.log ========"
cat jmeter.log

printf "\n"
echo "======== kpi.jtl ========"
cat kpi.jtl

printf "\n"
echo "======== error.log ========"
cat error.jtl

