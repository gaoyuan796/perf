import boto3
import logging
import argparse
#import click

def load_aws_params(client, region, prefix, util_product):

    logging.info('dataseeding.platform.account.password path in parame store: ' + prefix + '/' + util_product + '/dataseeding.platform.account.password')
    adminpw_param = client.get_parameter(Name = prefix + '/' + util_product + '/dataseeding.platform.account.password', WithDecryption = True)
    adminpw = adminpw_param['Parameter']['Value']

    return (adminpw)


def retrieve(rochestack, deployment_group, aws_region):

    adminpw = ""
    try:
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
    except Exception as e:
        logging.error("catched:" + str(e))

    return adminpw

#@click.command()
#@click.option('--rochestack', prompt=True, help="roche stack")
#@click.option('--deployment_group', prompt=True, help='deployment group')
#@click.option('--aws_region', prompt=True, help='aws region')
def processs_arguments():
    parser = argparse.ArgumentParser(description='Reference service Stack manager')

    parser.add_argument('--aws_region',
                        action='store',
                        dest='aws_region',
                        default=None,
                        help='AWS region to use for this comamnd')

    parser.add_argument('-s', '--rochestack',
                        action='store',
                        dest='rochestack',
                        required=True,
                        help='Name of the rochestack. Rochestack is an "instance" of a product (Set of microservices working together) like npdev100')

    parser.add_argument('--deployment_group',
                        action='store',
                        dest='deployment_group',
                        required=True,
                        help='deployment_group : deployment_group like astack')


    args = parser.parse_args()

    return args

def main():
    args = processs_arguments()

    logging.basicConfig(filename="Log_Test_File.txt", format='%(asctime)s - %(message)s', level=logging.INFO)
    print (retrieve(args.rochestack, args.deployment_group, args.aws_region))

if __name__ == '__main__':
    main()
