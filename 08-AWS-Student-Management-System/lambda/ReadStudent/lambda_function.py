
import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])


def lambda_handler(event, context):
    try:
        path_parameters = event.get('pathParameters') or {}
        student_id = path_parameters.get('studentId')

        if not student_id:
            if event.get('body'):
                body = json.loads(event['body'])
            else:
                body = event

            student_id = body.get('studentId')

        if not student_id:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'message': 'studentId is required'
                })
            }

        response = table.get_item(
            Key={'studentId': student_id}
        )

        student = response.get('Item')

        if not student:
            return {
                'statusCode': 404,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'message': 'Student not found'
                })
            }

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Student retrieved successfully',
                'student': student
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }

