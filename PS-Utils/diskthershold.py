import psutil

DISK_THRESHOLD = 85

disk = psutil.disk_usage("C:\\")

disk_usage = disk.percent

print("Disk Usage:", disk_usage, "%")

if disk_usage > DISK_THRESHOLD:
    print("WARNING: Disk Space Almost Full!")
else:
    print("Disk Space is Normal.")