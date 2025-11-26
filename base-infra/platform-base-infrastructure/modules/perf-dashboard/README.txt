Steps to import AWS Monitoring Dashboard:

1. Install terraform if not yet: https://k21academy.com/terraform-iac/terraform-installation-overview/

2. Login to AWS use samlapi and set env vars if required:

AWS_PROFILE=intperf
AWS_REGION=us-west-2
(unset aws key/secret env vars)

For debugging, set env var:
TF_LOG=DEBUG

3. Clone platform-base-infrastructure repo, checkout release branch:

Modify <env tfvars file> under environments dir and add missing params if required.

Go to modules/perf-dashboard/ dir, and run:

terraform init 
(terraform state rm 'aws_sns_topic.sns_topic'
 terraform state rm 'aws_cloudwatch_dashboard.main')
terraform plan -var-file="<env tfvars file>"
terraform apply -var-file="<env tfvars file>"

Merge <env tfvars file> change if necessary.

