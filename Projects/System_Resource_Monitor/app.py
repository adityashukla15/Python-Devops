import psutil

# Define thresholds
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 85

# CPU Monitoring
cpu_usage = psutil.cpu_percent(interval=1)

# RAM Monitoring
ram_usage = psutil.virtual_memory().percent

# Disk Monitoring
disk_usage = psutil.disk_usage("C:\\").percent

print("\n========== SYSTEM MONITOR ==========\n")

print("CPU Usage:", cpu_usage, "%")
print("RAM Usage:", ram_usage, "%")
print("Disk Usage:", disk_usage, "%")

print("\n========== ALERT STATUS ==========\n")

# CPU Check
if cpu_usage > CPU_THRESHOLD:
    print("WARNING: High CPU Usage!")
else:
    print("CPU Status: Normal")

# RAM Check
if ram_usage > RAM_THRESHOLD:
    print("WARNING: High RAM Usage!")
else:
    print("RAM Status: Normal")

# Disk Check
if disk_usage > DISK_THRESHOLD:
    print("WARNING: Disk Almost Full!")
else:
    print("Disk Status: Normal")

print("\n===================================")