#!/bin/bash

#for i in {0..19}
#do
#    let start=$i*500
#    let end=($i+1)*500+1
#    echo Convert from $start to $end
#    python3 updateKeycloak.py --client-id performance-testing --client-secret <client secret> --keycloak-host keycloak.intperf.platform.navify.com --start-number $start --end-number $end --realm navify-community --print_only false 
#    echo "Done $i times."
#done

python3 updateKeycloak.py --client-id performance-testing --client-secret <client secret> --keycloak-host keycloak.intperf.platform.navify.com --start-number 10001 --end-number 10002 --realm navify-community --print_only true
