#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "retrieve started"

python3 adminpw.py --deployment_group $2 --rochestack $1 --aws_region us-west-2

echo "retrieve completed"

