import psutil

memory = psutil.virtual_memory()

print("Total RAM:", memory.total / (1024 ** 3), "GB")
print("Available RAM:", memory.available / (1024 ** 3), "GB")
print("Used RAM:", memory.used / (1024 ** 3), "GB")
print("RAM Usage:", memory.percent, "%")