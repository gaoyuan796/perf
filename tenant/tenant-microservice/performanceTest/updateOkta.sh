#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "update tenant aliases started"

#export AWS_ACCESS_KEY_ID=AWSACCESSKEYID
#export AWS_SECRET_ACCESS_KEY=AWS_SECRETACCESSKEY

#uncomment if you would like to run the script from local
#ssh -f -L 5442:intperf-astack-tenantsdbpostgres.cluster-cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#ssh -f -L 5443:intperf-astack-rolesdbpostgres.cluster-cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#ssh -f -L 5442:appperf-astack-tenantsdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N
#ssh -f -L 5443:appperf-astack-rolesdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N


if [ $# -eq 2 ]; then
  python3 updateOkta.py --rochestack $1 --deployment_group $2 --aws-region us-west-2 --print_only 
fi

echo "update tenant aliases completed"

