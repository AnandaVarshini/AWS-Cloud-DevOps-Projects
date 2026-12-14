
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
        else:
            body = json.loads(event.get('body') or '{}')

        if not student_id:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'studentId is required'})
            }

        allowed_fields = ['name', 'email', 'course']
        updates = {
            key: value for key, value in body.items()
            if key in allowed_fields
        }

        if not updates:
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'No valid fields to update'})
            }

        update_expression = 'SET ' + ', '.join(
            f'#{key} = :{key}' for key in updates
        )

        expression_names = {
            f'#{key}': key for key in updates
        }

        expression_values = {
            f':{key}': value for key, value in updates.items()
        }

        response = table.update_item(
            Key={'studentId': student_id},
            UpdateExpression=update_expression,
            ExpressionAttributeNames=expression_names,
            ExpressionAttributeValues=expression_values,
            ConditionExpression='attribute_exists(studentId)',
            ReturnValues='ALL_NEW'
        )

        updated_student = response['Attributes']

        sns.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject='Student Updated',
            Message=json.dumps({
                'event': 'STUDENT_UPDATED',
                'student': updated_student
            })
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Student updated successfully',
                'student': updated_student
            })
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
