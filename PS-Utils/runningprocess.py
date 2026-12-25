import psutil

for process in psutil.process_iter(['pid', 'name']):
    print(process.info)

#uppose your server has a Python application consuming too much RAM.

#You can identify which process is consuming resources using psutil.