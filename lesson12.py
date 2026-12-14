def ask_free_space():
    free = 50
    return free

reading = ask_free_space()
print(reading)





def guardian_status():
    return "All good"

status = guardian_status()
print(status)

status = guardian_status()
print(status)


import shutil

disk = shutil.disk_usage("/")
print(disk)

free_gb = round(disk.free / 1_000_000_000, 1)
print(f"Free disk space {free_gb} GB")

if free_gb < 50:
    print("Warning: Low disk space")
else: 
    print("Disk looks healthy")


import time

now = time.strftime("%Y-%m-%d %H:%M")
print(now)

with open("guardian_log.txt", "a") as file:
    file.write(f"{now} - Free disk space: {free_gb} GB\n")

    

def check_disk():
    return 486.9

result = check_disk()
print(result)
