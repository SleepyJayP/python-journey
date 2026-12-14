try:
    free = int(input("Enter free disk %:  "))
    print(f"Disk check: {free}% free")
except ValueError:
    print("That's not a number!")


print("Guardian still running")

try:
    with open("missing_log.txt", "r") as files:
        print(files.read())
except FileNotFoundError:
    print("The file doesn't exist")

def ask_free_space():
    while True:
        try:
            free = int(input("Enter free disk %: "))
            break
        except ValueError:
            print("Numbers only, try again!")
    return free

reading = ask_free_space()
print(f"Guardian logged: {reading}% free")