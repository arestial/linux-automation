import psutil
import datetime 

cpu = psutil.cpu_percent(interval=1)
ram = psutil.virtual_memory()
disk = psutil.disk_usage('/')

boot = datetime.datetime.fromtimestamp(psutil.boot_time())
uptime = datetime.datetime.now() - boot

print(f"CPU:    {cpu}%")
print(f"RAM:    {ram.percent}% ({ram.used // 1024**2} MB / {ram.total // 1024**2} MB)")
print(f"Disk /: {disk.percent}% ({disk.used // 1024**3}) GB / {disk.total // 1024**3} GB)")
print(f"Aptime: {str(uptime).split('.')[0]}")