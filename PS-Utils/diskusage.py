import psutil

disk = psutil.disk_usage("C:\\")

print("Total Disk:", disk.total / (1024 ** 3), "GB")
print("Used Disk:", disk.used / (1024 ** 3), "GB")
print("Free Disk:", disk.free / (1024 ** 3), "GB")
print("Disk Usage:", disk.percent, "%")