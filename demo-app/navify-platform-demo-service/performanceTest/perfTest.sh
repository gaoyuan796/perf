#!/bin/bash
UUID=$1
docker_image_name_perf="platform-demo-service"
workspace="$(pwd)"
csv_path="$workspace/HelloWorld.csv"
jmx_path="$workspace/HelloWorld.jmx"
printf "\n"
echo "workspace: "
echo $workspace

sed -i.bak "s/PROTOCOL/http/g" $csv_path
sed -i.bak "s/SERVERURL/$docker_image_name_perf/g" $csv_path
sed -i.bak "s/LOGOUTURL/us.api.intperf.platform.navify.com/g" $csv_path
sed -i.bak "s/PORT/8080/g" $csv_path
sed -i.bak "s/THINKMIN/1000/g" $csv_path
sed -i.bak "s/THINKTIME/3000/g" $csv_path
#sed -i.bak "s/XNAVIFYTENANT/roche/g" $csv_path
sed -i.bak "s/AUTHTOKEN/Bearer eyJhbGciOiJSUzUxMiJ9.eyJpYXQiOjE1NTE5OTI2MTMsImV4cCI6MTg2NzI5MjYxMywiaXNzIjoiaHR0cHM6Ly9wbGF0Zm9ybS5uYXZpZnkuY29tIiwic3ViIjoiMTNlZDM2N2UtZjI5YS0xMWU4LWJhNTgtMjdiM2UzNjE4ZDE0IiwidGVuYW50X2lkIjoiMGYwNWEyNDAtZjI5YS0xMWU4LWE4ZDEtYWZkZGM2OWM0ZGI5Iiwicm9sZXMiOlsiY29tbW9uVXNlciJdLCJjbGFpbXMiOlsidmlld1BhdGllbnQiXX0.AKEr89rNCWcQGI2N-5a4w4cJmrc2av3oT2-auP4QmHoPG8Ur6phWY485t9Odlx84Lvgi7GRLy1lOU5HilAl-zpgFKkOqwgGzyKqC1aZpnFtDxFr5Ev4P6gn-Vagi3qyYQu3W0Ux8y777atAqLJ_RQy4X7lxEvGJU4yrkZND0rdVPXzrQAAYvfbhXKz7wr8CuOVLBOE5xq53e6CUFiiAaQNznEhtp2OTDCRS8Dd33i_2Xtyx_ekgf2_OxMaaM7awcx_-_aHkOXqp85muWDww1VutdgNETIio5o0_FkRbr1bMu60k4hUdyWBWo8Vd4gYlSt9Aybqmw2YAFQWqayFkdwg/g" $csv_path
sed -i.bak "s/TOKENHTTPHEADER/X-Platform-Key/g" $csv_path
sed -i.bak "s/PATH/\/platform-demo-service/g" $csv_path
sed -i.bak "s/OKTAURL/navify-perf-platform.okta.com/g" $csv_path
sed -i.bak "s/OKTACLIENTID/0oamfij9aTSGGMj7b356/g" $csv_path
sed -i.bak "s/STATE/eyJwcm92aWRlclR5cGUiOiJva3RhIiwiYXV0aHJlcUlkIjpudWxsLCJyZXR1cm5CeSI6InBvc3RNZXNzYWdlIiwicmV0dXJuVG8iOm51bGwsImFwcEFsaWFzIjoibnBkZW1vIiwidGVuYW50QWxpYXMiOiJucGRlbW8iLCJyYW5kb20iOiJra2hsMWoxY2h6ZSJ9/g" $csv_path
sed -i.bak "s/REDIRECTURL/https%3A%2F%2Fus.api.intperf.platform.navify.com%2Flogin_v2/g" $csv_path
#source $workspace/authToken.sh
printf "\n"
echo "HelloWorld.csv: "
cat $csv_path

sed -i.bak "s/OIDCTEST/false/g" $jmx_path

docker run --link $docker_image_name_perf:$docker_image_name_perf --net ${UUID}_demo-net --rm -v ${PWD}:${PWD} -w ${PWD} justb4/jmeter:5.3 -n -t HelloWorld.jmx

printf "\n"
echo "======== jmeter.log ========"
cat jmeter.log

printf "\n"
echo "======== kpi.jtl ========"
cat kpi.jtl

printf "\n"
echo "======== error.log ========"
cat error.jtl

