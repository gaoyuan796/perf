License Service Perf Tests:

0. Initial License Perf Data

    license
        appAlias/productAlias initperf-appalias20190918115157624
        older license 300 (ACTIVATED)
        new license 270 (tenant not in appAlias.csv, STAGED)
        test license 2
        total 572

        new license data seeding
        if tenantAlias not in listApp.csv
            create license with licenseDescription "perf license" and productAlias initperf-appalias20190918115157624

    entitlement
        STAGE 4
        NULL 300 (old license)
        ACTIVE 274 (new license)
        total 578

    Notes:
        productAlias can be different than the appAlias now. we can create multiple licenses but at a time only 1 license for a product/app/tenant can be active and subscriptionId needs to be unique
        usage config has no relation with the license at this moment, so you can create usage config without license

1. POST licenses

        appAlias(productAlias): initperf-appalias20190918115157624
        tenantUuid(listApp.csv): ${listTenantId}
        licenseDescription: perf license
        licenseName: platform-app-qa Perf License ${MSN}
            subentitlement
            productAlias: platform-app-qa-product-${productAlias}-${MRN}

        create licenses with appAlias/productAlias initperf-appalias20190918115157624 and tenantId in listApp.csv, subentitlement product alias should be starting with platform-app-qa, those license (appAlias initperf-appalias20190918115157624 with prodcutAlias starting as platform-app-qa) will be cleaned after test.

2. POST usages config and POST usage

        appAlias: initperf-appalias20190918115159037
        tenantAlias(listApp.csv): ${listTenantAlias}
        productAlias: initperf-appalias20190918115159037
        technicalResourceType: platform-app-qa-usagetype${MRN}

        usage_identity total 330
        30 appAlias initperf-appalias20190918115159037
        300 appAlias initperf-appalias20190918115157624

        30 usage config created during perf test will overwrite the exist usage_identity records, no need to cleanup?
        usage config may not have correspondence license with same appAlias/productAlias and tenanat

3. POST usages
        tenantAlias(listTenantUser.csv): ${listTenantAlias}
        appAlias: initperf-appalias20190918115157624
        productAlias: initperf-appalias20190918115157624
        technicalResourceType: initperf-usagetype

        There are 300 usage config for appAlias initperf-appalias20190918115157624, with license ACTIVATED entitlement status NULL


