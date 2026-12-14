
import json
import boto3
import os
import uuid

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

TABLE_NAME = os.environ['TABLE_NAME']
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        name = body.get('name')
        email = body.get('email')
        course = body.get('course')

        if not name or not email or not course:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'message': 'name, email and course are required'
                })
            }

        student_id = str(uuid.uuid4())

        student = {
            'studentId': student_id,
            'name': name,
            'email': email,
            'course': course
        }

        table.put_item(Item=student)

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject='Student Created',
            Message=json.dumps({
                'event': 'STUDENT_CREATED',
                'student': student
            })
        )

        return {
            'statusCode': 201,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Student created successfully',
                'student': student
            })
        }

    except Exception as e:
        print(f"Error: {str(e)}")

        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }
