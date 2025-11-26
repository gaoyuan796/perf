import boto3
import logging
import click

def load_aws_params(client, region, prefix, util_product):

    print('dataseeding.platform.account.password path in parame store: ' + prefix + '/' + util_product + '/dataseeding.platform.account.password')
    adminpw_param = client.get_parameter(Name = prefix + '/' + util_product + '/dataseeding.platform.account.password', WithDecryption = True)
    adminpw = adminpw_param['Parameter']['Value']

    return (adminpw)


def retrieve(rochestack, deployment_group, aws_region):
    session = boto3.Session()
    client = boto3.client('ssm', aws_region)
    region = aws_region
    prefix = '/platform/' + rochestack + '/' + deployment_group

    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    #if rochestack in [ 'intperf', 'appperf' ]:
    #    session = boto3.Session(region_name=aws_region, profile_name=rochestack)
    #    client = session.client('ssm')

    (adminpw) = load_aws_params(client, region, prefix,
    'platform_utils')

    return adminpw

@click.command()
@click.option('--rochestack', prompt=True, help="roche stack")
@click.option('--deployment_group', prompt=True, help='deployment group')
@click.option('--aws_region', prompt=True, help='aws region')

def main(rochestack, deployment_group, aws_region):

    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (retrieve(rochestack, deployment_group, aws_region))

if __name__ == '__main__':
    main()
