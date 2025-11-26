#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "remove user roles started"

#export AWS_ACCESS_KEY_ID=AWSACCESSKEYID
#export AWS_SECRET_ACCESS_KEY=AWSSECRETACCESSKEY

#if [ "$1" = "navifyperf" ]; then
#  ssh -f -L 5443:nd11posho0zuqth.cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#elif [ "$1" = "intperf" ]; then
#  ssh -f -L 5443:intperf-astack-rolesdbpostgres.cluster-cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#elif [ "$1" = "npappperf" ]; then
#  ssh -f -L 5443:npappperf-astack-rolesdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N
#elif [ "$1" = "appperf" ]; then
#  ssh -f -L 5443:appperf-astack-rolesdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N
#fi

python3 removeUserRoles.py --deployment_group $2 --rochestack $1 --aws-region us-west-2 --tenant_uuid $3 --app_uuid $4 

echo "remove user roles completed"

