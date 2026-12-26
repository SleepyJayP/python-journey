import shutil
import time



def write_log(free):
    now = time.strftime("%Y-%m-%d %H:%M")
    with open("guardian_log.txt", "a") as file:
        file.write(f"{now} - Free disk space: {free} GB\n")
       
        if free <= 50:
            file.write("WARNING: Low disk space\n")



def check_disk(): # "def" tool box, "check_disk" = tool in box. Checks disk space.
    disk = shutil.disk_usage("/")
    free_gb = round(disk.free / 1_000_000_000, 1)
    return free_gb
try:
    while True: #"while True" = Loop forever
        try:
            free = check_disk()
            print(f"Free:  {free} GB")
            write_log(free)
        except FileNotFoundError:
            print("Guardian: couldn't find this drive to check!")
        time.sleep(300) # "time.sleep(300)" = time to stop loop, so every 300 seconds.
except KeyboardInterrupt:
    print("Guardian: stopped patrol 👋")
    
    
    
