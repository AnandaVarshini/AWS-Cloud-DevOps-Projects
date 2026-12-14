
import json
import boto3
import os

sns = boto3.client('sns')

SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']


def lambda_handler(event, context):

    for record in event['Records']:

        try:
            message_body = record['body']

            try:
                message = json.loads(message_body)
            except json.JSONDecodeError:
                message = {'message': message_body}

            if isinstance(message, dict) and 'Message' in message:
                original_message = message['Message']
            else:
                original_message = message

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject='Student Management System Notification',
                Message=json.dumps(original_message, indent=2)
            )

        except Exception as e:
            print(f"Error processing message: {str(e)}")
            raise

    return {
        'statusCode': 200,
        'body': json.dumps(
            'Notifications processed successfully'
        )
    }
