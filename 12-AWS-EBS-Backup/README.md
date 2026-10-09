\# AWS EBS Volume and Snapshot Backup



\## Overview



This project demonstrates how to create and attach an Amazon Elastic Block Store (EBS) volume to an EC2 instance, format and mount the volume in Linux, store files, and create a snapshot for backup.



\## AWS Services Used



\* Amazon EC2

\* Amazon EBS

\* Amazon EBS Snapshots

\* Amazon VPC



\## Tasks Performed



\* Created an EBS volume.

\* Attached the volume to an EC2 instance.

\* Identified the disk using Linux commands.

\* Formatted and mounted the volume.

\* Created and verified files on the mounted volume.

\* Created an EBS snapshot for backup.



\## Linux Commands



```bash

lsblk

sudo mkdir -p /data

sudo mount /dev/xvdf /data

df -h

sudo touch /data/backup-test.txt

ls -l /data

```



\*\*Note:\*\* The device name `/dev/xvdf` is only an example. Verify the actual device using `lsblk` before mounting. Format a disk only after confirming it is the correct, empty volume.



\## Backup Process



1\. Create and attach an EBS volume in the same Availability Zone as the EC2 instance.

2\. Mount the volume on EC2.

3\. Store test files on the volume.

4\. Create a snapshot from the AWS console.

5\. Verify the snapshot status.



\## Security and Cost



\* Restrict access using appropriate IAM permissions.

\* EBS volumes and snapshots may incur charges.

\* Delete resources only after confirming they are no longer needed.



\## Screenshots



Project screenshots will be stored in the `screenshots` folder.



\## Learning Outcomes



\* Learned how to attach persistent block storage to EC2.

\* Practiced Linux disk identification and mounting.

\* Understood EBS snapshots and backup procedures.

\* Gained hands-on experience with AWS storage services.



\## Conclusion



This project demonstrates how Amazon EBS provides persistent storage for EC2 instances and how snapshots can be used to back up volume data.



