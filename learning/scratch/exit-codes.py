import sys

disk_usage = [40,90,70]

for i in disk_usage:
    if i >85:
        print ("Disk full")
        sys.exit(3)

print ("disk ok")