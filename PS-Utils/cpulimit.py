import psutil
cpu_usage=psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu_usage, "%")