import psutil

RAM_THRESHOLD = 80

memory = psutil.virtual_memory()

ram_usage = memory.percent

print("RAM Usage:", ram_usage, "%")

if ram_usage > RAM_THRESHOLD:
    print("WARNING: High RAM Usage!")
else:
    print("RAM Usage is Normal.")