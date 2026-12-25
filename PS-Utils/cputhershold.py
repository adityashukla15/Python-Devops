#A threshold is a predefined limit. When resource usage crosses that limit, we trigger an action.
import psutil

CPU_THERSHOLD=  50
cpu_usage = psutil.cpu_percent(interval=1)
print("CPU Usage:", cpu_usage, "%")
if cpu_usage > CPU_THERSHOLD:
    print("WARNING: High CPU Usage!")
else:
    print("CPU Usage is Normal.")