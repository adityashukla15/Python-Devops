import psutil

for process in psutil.process_iter(['pid', 'name', 'memory_percent']):

    try:
        memory = process.info['memory_percent']

        if memory > 5:
            print("Process:", process.info['name'])
            print("PID:", process.info['pid'])
            print("Memory Usage:", round(memory, 2), "%")
            print("----------------------")

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass