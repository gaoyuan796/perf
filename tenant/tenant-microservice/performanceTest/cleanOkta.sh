#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "remove tenants started"

#uncomment if you would like to run the script from local
#ssh -f -L 5442:intperf-astack-tenantsdbpostgres.cluster-cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#ssh -f -L 5443:intperf-astack-rolesdbpostgres.cluster-cz6cxmyxvx8h.us-west-2.rds.amazonaws.com:5432 bhost-intperf -N
#ssh -f -L 5442:appperf-astack-tenantsdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N
#ssh -f -L 5443:appperf-astack-rolesdbpostgres.cluster-cmpptshehuzl.us-west-2.rds.amazonaws.com:5432 bhost-appperf -N


python3 cleanOkta.py --rochestack $1 --deployment_group $2 --aws-region us-west-2 

echo "remove tenants completed"

