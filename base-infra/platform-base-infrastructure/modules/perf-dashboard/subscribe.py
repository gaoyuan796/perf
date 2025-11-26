import boto3
import argparse
import logging


def processs_arguments():
    parser = argparse.ArgumentParser(description='Reference service Stack manager')

    parser.add_argument('--aws-region',
                        action='store',
                        dest='aws_region',
                        default=None,
                        help='AWS region to use for this comamnd')

    parser.add_argument('--aws-account',
                        action='store',
                        dest='aws_account',
                        default=None,
                        help='AWS account to use for this comamnd')

    parser.add_argument('-s', '--rochestack',
                        action='store',
                        dest='target_rochestack',
                        required=True,
                        help='Name of the rochestack. Rochestack is an "instance" of a product (Set of microservices working together) like npdev100')

    parser.add_argument('--deployment_group',
                        action='store',
                        dest='deployment_group',
                        required=True,
                        help='deployment_group : deployment_group like astack')

    parser.add_argument('--warning_subscribe_list',
                        action='store',
                        dest='warning_subscribe_list',
                        required=False,
                        help='warning subscribe list : warning email subscribe list')

    parser.add_argument('--critical_subscribe_list',
                        action='store',
                        dest='critical_subscribe_list',
                        required=False,
                        help='critical subscribe list : critical email subscribe list')

    args = parser.parse_args()

    return args


class SnsWrapper:
    """Encapsulates Amazon SNS topic and subscription functions."""
    def __init__(self, sns_client):
        """
        :param sns_client: A Boto3 Amazon SNS client.
        """
        self.sns_client = sns_client

    def subscribe(self, topic, protocol, endpoint):
        """
        Subscribes an endpoint to the topic. Some endpoint types, such as email,
        must be confirmed before their subscriptions are active. When a subscription
        is not confirmed, its Amazon Resource Number (ARN) is set to
        'PendingConfirmation'.

        :param topic: The topic to subscribe to.
        :param protocol: The protocol of the endpoint, such as 'sms' or 'email'.
        :param endpoint: The endpoint that receives messages, such as a phone number
                         (in E.164 format) for SMS messages, or an email address for
                         email messages.
        :return: The newly added subscription.
        """
        try:
            subscription = self.sns_client.subscribe(
                TopicArn=topic,
                Protocol=protocol,
                Endpoint=endpoint,
                Attributes={
                },
                ReturnSubscriptionArn=True
            )
            logging.info("Subscribed %s %s to topic %s.", protocol, endpoint, topic)
        except:
            logging.exception(
                "Couldn't subscribe %s %s to topic %s.", protocol, endpoint, topic)
            raise
        else:
            return subscription


def subscribing(args):
    session = boto3.Session()
    client = boto3.client('sns', args.aws_region)
    # To run locally, uncomment the following lines below and put your aws credential under ~/.aws
    #session = boto3.Session(region_name=args.aws_region, profile_name=args.target_rochestack)
    #client = session.client('sns')

    snswrapper = SnsWrapper(client)
    if args.warning_subscribe_list is not None:
        for x in args.warning_subscribe_list.split(','):
            snswrapper.subscribe('arn:aws:sns:' + args.aws_region + ':' + args.aws_account + ':Platform_Performance_Warning_Topic', 'email', x)
    if args.critical_subscribe_list is not None:
        for x in args.critical_subscribe_list.split(','):
            snswrapper.subscribe('arn:aws:sns:' + args.aws_region + ':' + args.aws_account + ':Platform_Performance_Critical_Topic', 'email', x)


def main():
    args = processs_arguments()
    logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
    print (subscribing(args))

if __name__ == '__main__':
    main()
