import psutil

network = psutil.net_io_counters()

print("Bytes Sent:", network.bytes_sent)
print("Bytes Received:", network.bytes_recv)
print("Sent MB:", network.bytes_sent / (1024 ** 2))
print("Received MB:", network.bytes_recv / (1024 ** 2))