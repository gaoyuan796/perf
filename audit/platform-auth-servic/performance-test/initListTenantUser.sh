#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "perf data seeding started"

if [ $# -eq 3 ]; then
  python3 initListTenantUser.py --rochestack $1 --deployment_group $2 --aws-region $3 
fi

echo "perf data seeding completed"

