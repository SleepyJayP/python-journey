# ============================================================
#  MY PYTHON CHEAT SHEET
# ============================================================
#   1. Print + f-strings      8. Try / except
#   2. Input + int()          9. Modules
#   3. If / elif / else      10. Time
#   4. Loops                 11. while True
#   5. Lists                 12. Dictionaries
#   6. Functions             13. Tuples
#   7. Files                 14. Git (terminal only)
# ============================================================


# ==== 1. PRINT + F-STRINGS ====
# print()   = everything within the () gets printed
# f-string  = swaps {free} for its value (the {} disappear)
# Rule: copy -> swap -> (everything in quotes prints!)

free = 486.9
print(f"Free disk space: {free} GB")   # Free disk space: 486.9 GB


# ==== 2. INPUT + INT() ====
# input()   = serves as a waiter, waits for an input
#             ALWAYS gives back a str (text)
# int()     = turns text into a whole number (int = integer)

reading = int(input("Free space in GB: "))
print(f"You typed {reading} GB")


# ==== 3. IF / ELIF / ELSE ====
# if        = a door: only runs the code inside when the condition is true
# elif      = "else if": only checked if everything above was false
# else      = runs when nothing above was true
# <=        = less than OR equal to
# Python checks from top to bottom.
# Don't forget: the ":" at the end of each line + indent the inside!

if reading <= 20:
    print("CRITICAL")
elif reading <= 50:
    print("WARNING")
else:
    print("OK")

print(10 <= 50)   # True, because 10 is LESS than 50


# ==== 4. LOOPS ====
# for loop   = repeats the indented code once per lap around the track
# range(3)   = 3 laps, counting 0, 1, 2 (starts at 0!)
# while loop = keeps doing laps WHILE the condition is True, stops when it's False

for i in range(3):
    print(f"Check {i}: disk OK")

# print runs BEFORE the subtraction, so 30 prints first (top to bottom!)
# stops when free > 0 is False
free = 30
while free > 0:
    print(f"Free: {free} GB")
    free = free - 10


# ==== 5. LISTS ====
# list      = holds multiple values in one variable
# [0]       = the first item, 0 steps from the start
# [-1]      = the last item (the newest reading!)
# .append() = adds a new value to the END of the list
# len()     = how many (counts from 1)

readings = [480, 475, 470]
readings.append(465)
print(readings[0])     # 480
print(readings[-1])    # 465
print(len(readings))   # 4


# ==== 6. FUNCTIONS ====
# def       = programs a button, but NOTHING runs until you press it
# call      = presses the button: guardian_banner() (no def, no colon, needs ())
# x         = what goes IN
# return    = hands back the RESULT so print or a variable can catch it

def guardian_banner():
    print("🛡️ Guardian is running")


def double(x):
    return x * 2


guardian_banner()
double(5)          # nobody catches it, so nothing shows
print(double(5))   # print catches the cup: 10


# ==== 7. FILES ====
# "w"       = WIPES everything in the file, then writes ⚠️ BE CAREFUL!
# "a"       = APPENDS (adds to the end), keeps what's already there ✅ Guardian's log uses this!
# "r"       = only reads, doesn't create a file
# "\n"      = new line (like pressing Enter), without it lines end up glued together

with open("cheat_test.txt", "w") as file:
    file.write("Disk OK\n")

with open("cheat_test.txt", "a") as file:
    file.write("WARNING: low space\n")

with open("cheat_test.txt", "r") as file:
    print(file.read())


# ==== 8. TRY / EXCEPT ====
# try       = attempts the code. If an error happens, it skips the rest and jumps to except
# except    = the safety net. Runs MY backup code instead of crashing
#             The name must MATCH the error (ValueError, FileNotFoundError...)

try:
    with open("missing.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Log not found")


# ==== 9. MODULES ====
# import       = opens the toolbox. Without it -> NameError
# toolbox.tool = shutil.disk_usage (the dot means "grab this tool from that box")

import shutil

disk = shutil.disk_usage("/")
free_gb = round(disk.free / 1_000_000_000, 1)
print(f"Free: {free_gb} GB")


# ==== 10. TIME ====
# %m = month, %d = day, %H = hour (24hr), %M = minute (capital M = Minute!)
# time.sleep(3) = pauses the program for 3 seconds, then continues

import time

print(time.strftime("%m-%d %H:%M"))
print("Checking disk...")
time.sleep(3)
print("Done")


# ==== 11. WHILE TRUE ====
# while True      = loops forever, like someone stomping the gas pedal
# time.sleep(300) = the brakes: waits 300 seconds between laps
# Ctrl + C        = stops it in the terminal ("KeyboardInterrupt", not to worry)


# ==== 12. DICTIONARIES ====
# dictionary      = labels (keys) connected to values
#                   the dict is the toolbox, "disk" is a key inside with a value of 470
# d["key"]        = get one value
# d["key"] = 20   = replaces it, or adds it if it's new (new keys go at the end)
# KeyError        = the key (label) is missing
# d.get("key", 0) = my failsafe: gives 0 instead of a KeyError if the key is missing
# d.items()       = the key AND the value each lap, like a meal instead of just a burger

readings = {"disk": 470, "ram": 8}
readings["cpu"] = 20
print(readings["disk"])         # 470
print(readings.get("gpu", 0))   # 0

for key, value in readings.items():
    print(f"{key}: {value}")    # one lap = one line


# ==== 13. TUPLES ====
# tuple       = permanent values
# () vs []    = () can't be changed, [] can be altered
# TypeError   = that type can't do what you asked, like changing a tuple
# unpacking   = handing out every value, one per name, in order
# (5) vs (5,) = (5) is an int, (5,) is a tuple. The comma makes it!

limits = (20, 50)
critical, warning = limits
print(warning)   # 50


# ==== 14. GIT ==== (ONLY USABLE IN TERMINAL, one command per line!)
#
# --- Every time I save my work ---
# git status              = what changed?
# git add .               = step into the frame ("." = everything in this folder, except ignored files)
# git commit -m "message" = take a snapshot + attach this note
# git push                = upload it to GitHub
#
# --- One-time setup ---
# git init                       = starts tracking a folder (init = initialize)
# git config --global user.name  = my name tag (--global = every project on this Mac)
# git remote add origin <url>    = saves GitHub's address ("origin" = its nickname)
# git push -u origin main        = first upload
#
# --- Words to know ---
# commit    = a save point, a snapshot of my files at one moment
# history   = the save file list, every commit with its note
# GitHub    = cloud save, my saves stored online
# .git      = hidden folder, the memory card where every save lives
# empty     = no save point yet (0 commits)
# untracked = git sees the file, but it isn't in any save point
# nothing to commit = no new changes to save
#
# My repo: https://github.com/SleepyJayP/python-journey.git
