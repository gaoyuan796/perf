#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "clean consumer started"

if [ $# -eq 2 ]; then
  python3 removeConsumer.py --rochestack $1 --deployment_group $2 --aws-region us-west-2 
fi

echo "clean consumer completed"

