#!/bin/bash

docker_image_name_perf="platform-role-service"
workspace="$(pwd)"
csv_path="$workspace/RoleMgmt.csv"
yml_path="$workspace/RoleMgmt.yml"
jmx_path="$workspace/RoleMgmt.jmx"
printf "\n"
echo "workspace: "
echo $workspace

sed -i "s/PROTOCOL/http/g" $csv_path
sed -i "s/SERVERURL/$docker_image_name_perf/g" $csv_path
sed -i "s/PORT/8080/g" $csv_path
sed -i "s/THINKTIME/3000/g" $csv_path
sed -i "s/AUTHTOKEN/Bearer eyJhbGciOiJSUzUxMiJ9.eyJleHAiOjYxNTUwODgyMDgyLCJqdGkiOiJFNUR4RlFJQXE5V0FURXYzcWxvYnRRIiwiaWF0IjoxNTUwODgwMDM0LCJzdWIiOiJkaXNAcm9jaGUuY29tIiwidWlkIjoiMDB1amhucHByY0RJVnB5UlAwaDcifQ.thWnpmMcJHEHNu7fJB-vWubjxn6Uy0pQtUdoVe_wgnilXdvJH7BBpW4ZOIMBqRADeKIVV_4hkY9NEPVRExb4S9I-Av-olAHUlJfvB5COUFkNq7k2GzGaiZagRa_j-cP61SZiAEhkHnHEb7f14OuudK8G9UqSkYFcUxTQ2DD829FlWtRSkUScDhq7dbizs3w-G3mM7mVNInQdBZn6a1nygqZUFnLuLa5LtfIiI73F28nvAgfxOcSByPv8p7Sw0EyeGrnQ_XN-QIP8ujSI2WNgn1suJAxSJRicOvao5J0_-xiYmK-Sg3gbf1FA_ttmhx90JRWpMsguvshglUSGuCuNag/g" $csv_path
sed -i "s/TENANTID/7f242e28-105a-40a8-967c-d1afe1375479/g" $csv_path
sed -i "s/APPID/617c4dcb-b17e-4b06-b846-a4c08b9d6e9d/g" $csv_path
sed -i "s/APIGATEWAYID/859e1a20-1a8f-4417-aaba-31ae4ea99d36/g" $csv_path
sed -i "s/APPALIAS/pcs/g" $csv_path
sed -i "s/TENANTALIAS/Aliasd2486406-1c73-49b3-89c0-feb9e399ac4c/g" $csv_path
sed -i "s/SETUPTID/05d16b0c-01f2-44bc-8c90-e7ae68fc0cd0/g" $csv_path
sed -i "s/SETUPUSERID/3d9b3aa6-ede6-40a8-ae64-3fa680b8abfd/g" $csv_path
sed -i "s/SETUPUSEREXTERNALID/00ujhnpprcDIVpyRP0h7/g" $csv_path
#source $workspace/authToken.sh
printf "\n"
echo "RoleMgmt.csv: "
cat $csv_path

sed -i "s/NUMBEROFUSERS/1/g" $yml_path
sed -i "s/RAMPUPPERIOD/1s/g" $yml_path
sed -i "s/LOOPCOUNT/1/g" $yml_path
sed -i "s/DURATION/10m/g" $yml_path
printf "\n"
echo "RoleMgmt.yml"
cat $yml_path

sed -i "s/SETUP/true/g" $jmx_path

docker run --link $docker_image_name_perf:$docker_image_name_perf --rm --net docker_default -v $workspace/logs:/tmp/artifacts -v $workspace:/bzt-configs blazemeter/taurus:1.13.2.1 RoleMgmt.yml
