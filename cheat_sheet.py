# ===== 1. PRINT + F-STRINGS =====
# print() = Everything within () get's printed. 
# f-string = "(f'Free disk space: {free} GB") - takes away {} from the output. It also swaps in the variables value- "puts the value of {free} for its value."
# Rule: copy -> swap -> (everything in quotes prints!)

free = 486.9
print(f"Free disk space: {free} GB")
# Output: Free disk space: 486.9 GB

# ==== 2. INPUT + INT() ====
# input() = Serves as a waiter, waits for an input.
# input() ALWAYS gives back a str (type) - bc input gives back text
# int() = turns text into a whole number. "Int" = Integer
reading = int(input("Free space in GB"))
print(f"You typed {reading} GB")

# ==== 3. IF / ELIF / ELSE ====
# if = a door : only runs the code inside when the condition is true
# elif = "else if": only checked if everything above was fasle. Checks expressions from top to bottom. 
# else = runs when nothing above was true
# Don't forget: the ":" at the end of each line + indent the inside!
# <= means equal/Less than 
if reading <= 20:
    print("CRITICAL")
elif reading <= 50:
    print("WARNING")
else:
    print("OK")

print(10 <= 50) #True, because 10 is LESS than 50.

# ==== 4. LOOPS ====
# for loop = repeats the indented code once per lap around the track
# range(3) = 3 laps, counting 0, 1, 2 (starts at 0!)
# while loop = keeps doing laps WHILE the condition is True, stops when it's False
for i in range(3):
    print(f"Check {i}: disk OK")
# print runs BEFORE subtract so like it would take in account "30" first(top to bottom!), stops when free > 0 False
free = 30 
while free > 0:
    print(f"Free: {free} GB")
    free = free - 10

# ==== 5. LISTS ====
# list = instead of having multiple variables, a list holds multiple values in one
# [] = which one (steps from 0)
# [0] =  the first item, 0 steps from the start
# [-1] = start from the last item (the newest reading!)
# .append() = adds a new value to the END of the list
# len() = how many (counts from 1) 
readings = [480, 475, 470] 
readings.append(465)
print(readings[0])
print(readings[-1])
print(len(readings))

# ==== 6. FUNCTIONS ====
# def = assigned/ programs a button, but NOTHING runs untill you call it(press it)
# call = guardian_banner() -> presses the button (no def, no colon, needs ())
def gurdian_banner():
    print("🛡️ Guardian is running")


def double(x):   # x = what goes IN 
    return x * 2 # return = hands back the RESULT (not the input) so print or variable can catch it
double(5)
print(double(5)) # print catches the cup.

# ==== 7. FILES ====
# "w" = WIPES everything in the fiels, then writes.  ⚠️ BE CAREFUL!
# "a" = APPENDS (adds to the end), keeps what's already there ✅ Guardain's log users this!
# "\n" = new line (press Enter ) - without "\n" lines end up glued together. 
# "r" = only reads lines, doens't create a file.
with open("cheat_test.txt", "w") as file:
    file.write("Disk OK\n")

with open("cheat_test.txt", "a") as file:
    file.write("WARNING: low space\n")

with open("cheat_test.txt", "r") as file:
    print(file.read())

# ==== 8. TRY / EXCEPT =====
# "try" = attempts the code. If an error happens, it skips the rest and jumps to except
# "except" = the saftey net. Catches the error and runs MY back up code instead of crashing
#            The name must MATCH the error code (ValueError or FIleNotFoundError)
try: 
    with open("missing.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Log not found")

# ==== 9. MODULES ====
# import = opens the toolbox. Without it -> NameError
# toolbox.tool -> shutil.disk_usage (the dot means "grab this tool from that box")
import shutil

disk = shutil.disk_usage("/")
free_gb = round(disk.free / 1_000_000_000, 1)
print(f"Free: {free_gb} GB")

# ==== 10. TIME ====
import time
print(time.strftime("%m-%d %H:%M")) # %m = month, %d = day, %H= hour (24hr), %M = minute (captial M = Minute!)

print("Checking disk...")
time.sleep(3) # time.sleep(3) = pauses the program for 3 seconds, then continues
print("Done")


# ==== while True ====
# while True = loops forever, like someone stomping the gas peddle.
# time.sleep(300) = 300 represents how often to stop. Like the breaks.
# Ctrl + C = ends the task, "KeyboardInterrupt" not to worry, stops it in terminal.

# ==== 11. Dictionaries ====
# "key": value = inside {} it's written "cpu": 20, and to add one later it's "readings["cpu"] = 20"
# "d["key"]| Get one value
# "Key Error" = when a key(label) is missing. (values can be anything, even 0)
# d["key"] = ... replaces or adds
# New keys go at the end, remember python reads top to bottom. 
# dictionary =  A combination of labels (keys) connected to values.
readings = {"disk": 470, "ram": 8}
# readings is the toolbox, inside the tools box disk is a key with a value of 470, ram is also a key set to a value of 8. 
# for key, value in d.items(): = a bundle of keys, like a meal instead of just a burger. You get the key AND the value each lap. (The loop + print puts each on its own line.)
# d.get("key", 0) = if the key isn't recognized instead of KeyError it is replaced with a 0. 0 Serving as a failsafe.

#==== 14. Git ==== ONLY USABLE IN TERMINAL
# "commit" = a save point, a snapshot of your files at one moment. 
# "history" = save file list, every commit, with a note on each.
# "GitHub" = cloud save, your saves stored online. 
# "git config" = changes git's settings
# "--global" = for every project on this MAC
# "user.name" = the setting we're changing
# "Jhordan Porres-Rodriguez" = my name tag
# "git" = hey git
# "init" = short for 'intalize' which is a tool that starts tracking a folder.
# "Intialize" = Started
# "empty" = no save point yet (0 commits)
# ".../.git/" = git made a hidden folder called ".git". That's the memroy card where every save lives.
# "untracked" = git sees the file, but it isn't in any save point
#"nothing commited" = 0 save points so far
#"git add" = step into the frame
#"." = everything in this folder (except ignored files)
#git remote add origin https://github.com/SleepyJayP/python-journey.git
# "git remote" = online copies of my repo
# "add" = save a new copy
# "origin" = it's nickname(the standard name everyone uses)
# "https://...git" = the actual address
# "git remote add origin url" = save github;s address (once)
# "git push -u origin main" = first upload
# "git push" = every upload after that
# "git commit -m "message"" = take a snapshot + attach this note

