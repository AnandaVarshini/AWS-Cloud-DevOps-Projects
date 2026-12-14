
import json
import boto3
import os
import uuid

s3 = boto3.client('s3')

BUCKET_NAME = os.environ['BUCKET_NAME']


def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        student_id = body.get('studentId')
        file_name = body.get('fileName')
        content_type = body.get(
            'contentType',
            'application/octet-stream'
        )

        if not student_id or not file_name:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({
                    'message': 'studentId and fileName are required'
                })
            }

        unique_name = (
            str(uuid.uuid4()) + '-' + os.path.basename(file_name)
        )

        object_key = (
            f"student-documents/{student_id}/{unique_name}"
        )

        upload_url = s3.generate_presigned_url(
            'put_object',
            Params={
                'Bucket': BUCKET_NAME,
                'Key': object_key,
                'ContentType': content_type
            },
            ExpiresIn=300
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Upload URL generated successfully',
                'uploadUrl': upload_url,
                'objectKey': object_key,
                'expiresIn': 300
            })
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': str(e)})
        }
