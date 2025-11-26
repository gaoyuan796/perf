#!/bin/bash
PATH=/usr/local/bin:/usr/local/sbin:~/bin:/usr/bin:/bin:/usr/sbin:/sbin
  
echo "update valid user email started"

if [ $# -eq 2 ]; then
  python3 validUserEmail.py --rochestack $1 --deployment_group $2 --aws-region us-west-2 
fi

echo "update valid user email completed"

