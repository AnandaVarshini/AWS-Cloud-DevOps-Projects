
import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

table = dynamodb.Table(os.environ['TABLE_NAME'])
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']


def lambda_handler(event, context):
    try:
        path_parameters = event.get('pathParameters') or {}
        student_id = path_parameters.get('studentId')

        if not student_id:
            body = json.loads(event.get('body') or '{}')
            student_id = body.get('studentId')

        if not student_id:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'studentId is required'})
            }

        response = table.delete_item(
            Key={'studentId': student_id},
            ReturnValues='ALL_OLD'
        )

        deleted_student = response.get('Attributes')

        if not deleted_student:
            return {
                'statusCode': 404,
                'body': json.dumps({'message': 'Student not found'})
            }

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject='Student Deleted',
            Message=json.dumps({
                'event': 'STUDENT_DELETED',
                'student': deleted_student
            })
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Student deleted successfully',
                'student': deleted_student
            })
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
