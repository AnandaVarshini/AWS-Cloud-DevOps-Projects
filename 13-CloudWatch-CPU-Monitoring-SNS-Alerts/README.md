\# Amazon CloudWatch CPU Monitoring \& SNS Email Alerting



\## Project Overview

This project demonstrates how to monitor EC2 CPU utilization using Amazon CloudWatch and receive automatic email notifications through Amazon SNS.



\## AWS Services Used

\- Amazon EC2

\- Amazon CloudWatch

\- Amazon SNS

\- Amazon Linux 2023



\## Architecture



EC2 Instance → CloudWatch CPU Monitoring → CloudWatch Alarm → SNS Topic → Email Notification



\## Implementation Steps



1\. Launched an Amazon Linux 2023 EC2 instance.

2\. Created an SNS Standard topic named `CloudWatch-CPU-Alerts`.

3\. Configured and confirmed an email subscription.

4\. Created a CloudWatch alarm named `High-CPU-Alarm-Lab`.

5\. Configured CPU utilization threshold to 70%.

6\. Installed `stress-ng` on the EC2 instance.

7\. Generated CPU load to trigger the CloudWatch alarm.

8\. Verified the alarm notification through email.

9\. Observed the alarm return to OK after CPU usage decreased.



\## Commands Used



```bash

\# Install stress-ng

sudo dnf install -y stress-ng



\# Check CPU utilization

top



\# Generate CPU load for 3 minutes

stress-ng --cpu $(nproc) --timeout 180s \&



\# Check available CPU cores

nproc

```



\## Expected Results



\- EC2 instance successfully launched.

\- SNS email subscription confirmed.

\- CloudWatch alarm initially in OK state.

\- CPU utilization increased above 70%.

\- CloudWatch alarm transitioned to In alarm.

\- SNS email notification received.

\- Alarm returned to OK after the stress test ended.



\## Screenshots



Screenshots of the following implementations will be added:



1\. EC2 instance running.

2\. SNS topic and email subscription.

3\. CloudWatch alarm in OK state.

4\. High CPU utilization.

5\. CloudWatch alarm in In alarm state.

6\. SNS email notification.



\## Learning Outcomes



\- Understanding CloudWatch metrics.

\- Creating CloudWatch alarms.

\- Configuring SNS email notifications.

\- Monitoring EC2 CPU utilization.

\- Simulating CPU load using Linux tools.



\## Cleanup



Terminated the EC2 instance and deleted the CloudWatch alarm and SNS topic to avoid unnecessary AWS charges.

