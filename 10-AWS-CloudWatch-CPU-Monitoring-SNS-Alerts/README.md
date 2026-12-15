\# Amazon CloudWatch CPU Monitoring \& SNS Email Alerting



\## Project Overview



This project demonstrates how to monitor Amazon EC2 CPU utilization using Amazon CloudWatch and receive automatic email notifications through Amazon SNS when CPU usage exceeds a configured threshold.



The project uses a CPU stress test to simulate high CPU utilization and verify CloudWatch alarm notifications.



\## AWS Services Used



\- Amazon EC2

\- Amazon CloudWatch

\- Amazon SNS

\- Amazon Linux 2023



\## Architecture



```text

EC2 Instance

&#x20;    |

&#x20;    v

CloudWatch CPU Monitoring

&#x20;    |

&#x20;    v

CloudWatch Alarm

&#x20;    |

&#x20;    v

Amazon SNS Topic

&#x20;    |

&#x20;    v

Email Notification

```



\## Implementation Steps



1\. Launched an Amazon Linux 2023 EC2 instance.

2\. Created an SNS Standard topic named `CloudWatch-CPU-Alerts`.

3\. Configured and confirmed an email subscription.

4\. Created a CloudWatch alarm named `High-CPU-Alarm-Lab`.

5\. Configured the CPU utilization threshold to 70%.

6\. Installed `stress-ng` on the EC2 instance.

7\. Generated CPU load to trigger the CloudWatch alarm.

8\. Verified the alarm notification through email.

9\. Observed the alarm return to OK after CPU utilization decreased.



\## Commands Used



\### Install stress-ng



```bash

sudo dnf install -y stress-ng

```



\### Check CPU utilization



```bash

top

```



\### Check available CPU cores



```bash

nproc

```



\### Generate CPU load for 3 minutes



```bash

stress-ng --cpu $(nproc) --timeout 180s \&

```



\## Expected Results



\- EC2 instance successfully launched.

\- SNS email subscription confirmed.

\- CloudWatch alarm initially in OK state.

\- CPU utilization increased above 70%.

\- CloudWatch alarm transitioned to IN ALARM.

\- SNS email notification received.

\- Alarm returned to OK after the stress test ended.



\## Screenshots



The following screenshots demonstrate the project implementation:



1\. EC2 instance running.

2\. SNS topic and confirmed email subscription.

3\. CloudWatch alarm in OK state.

4\. High CPU utilization during stress testing.

5\. CloudWatch alarm in IN ALARM state.

6\. SNS email notification.



\## Learning Outcomes



\- Understanding Amazon CloudWatch metrics.

\- Creating and configuring CloudWatch alarms.

\- Configuring SNS email notifications.

\- Monitoring EC2 CPU utilization.

\- Simulating CPU load using Linux tools.

\- Understanding event-driven

