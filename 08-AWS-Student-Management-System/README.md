\# AWS Student Management System



\## Project Overview



The AWS Student Management System is a serverless application that manages student records using AWS services. It supports creating, reading, updating, and deleting student information, uploading student documents, and sending automated notifications.



\## AWS Services Used



\- \*\*Amazon API Gateway\*\* – Provides REST API endpoints.

\- \*\*AWS Lambda\*\* – Executes serverless application logic.

\- \*\*Amazon DynamoDB\*\* – Stores student records.

\- \*\*Amazon S3\*\* – Stores student documents.

\- \*\*Amazon SNS\*\* – Sends email notifications.

\- \*\*Amazon SQS\*\* – Queues student event notifications.

\- \*\*Amazon CloudWatch\*\* – Monitors Lambda errors using alarms.

\- \*\*AWS IAM\*\* – Manages permissions and access.



\## Architecture



API Gateway → Lambda → DynamoDB



Student events → SNS → SQS → Lambda → SNS Email Notifications



Document upload → API Gateway → Lambda → Pre-signed S3 URL → Amazon S3



\## Features



1\. Create student records.

2\. Retrieve student details.

3\. Update student information.

4\. Delete student records.

5\. Generate pre-signed URLs for secure document uploads to S3.

6\. Send automated email notifications.

7\. Process queued notifications using SQS and Lambda.

8\. Monitor Lambda errors using CloudWatch alarms.



\## API Endpoints



| Method | Endpoint | Operation |

|---|---|---|

| POST | `/students` | Create student |

| GET | `/students/{studentId}` | Read student |

| PUT | `/students/{studentId}` | Update student |

| DELETE | `/students/{studentId}` | Delete student |

| POST | `/students/documents/upload` | Generate document upload URL |



\## Project Structure



```text

08-AWS-Student-Management-System/

│

├── lambda/

│   ├── CreateStudent/

│   ├── ReadStudent/

│   ├── UpdateStudent/

│   ├── DeleteStudent/

│   ├── UploadStudentDocument/

│   └── StudentNotificationProcessor/

│

├── screenshots/

│   ├── 01-DynamoDB/

│   ├── 02-S3/

│   ├── 03-Lambda/

│   ├── 04-API-Gateway/

│   ├── 05-SNS-SQS/

│   ├── 06-CloudWatch/

│   └── 07-Testing/

│

├── tests/

└── README.md

```



\## Security



\- S3 Block Public Access is enabled.

\- Document uploads use pre-signed URLs.

\- IAM roles and policies control AWS service permissions.

\- AWS credentials and sensitive information should not be stored in this repository.



\## Testing



The CRUD API operations were tested using PowerShell.

Document upload was tested using an S3 pre-signed URL.

SNS email notifications and SQS notification processing were tested.

CloudWatch alarms were configured to monitor Lambda errors.



\## Learning Outcomes



\- Serverless application development

\- AWS Lambda and API Gateway integration

\- DynamoDB operations

\- S3 document upload using pre-signed URLs

\- Event-driven architecture using SNS and SQS

\- IAM permissions and CloudWatch monitoring



\## Region



AWS Region: `us-east-1`



\## Author



B.Tech Information Technology Student



