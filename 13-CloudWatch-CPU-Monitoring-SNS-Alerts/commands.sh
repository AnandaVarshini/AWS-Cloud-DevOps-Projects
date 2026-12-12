
#!/bin/bash

# 1. Update Amazon Linux packages
sudo dnf update -y

# 2. Install stress-ng
sudo dnf install -y stress-ng

# 3. Check CPU cores
nproc

# 4. Monitor CPU utilization
top

# 5. Generate CPU load for 3 minutes
stress-ng --cpu $(nproc) --timeout 180s &

# 6. Check running stress processes
ps aux | grep stress-ng
