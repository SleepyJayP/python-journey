from rich import print

readings = [72, 65, 58, 41, 8]

print(f"[cyan]Total checks: {len(readings)}[/]")
print(f"[cyan]Latest reading: {readings[-1]}%[/]")


for reading in readings:
    if reading < 10:
        print(f"[red]free, disk space LOW![/]")
    else:
        print(f"[green] {reading}% free, OK[/]")


songs = ["Intro", "Bassline", "Drop", "Outro"]
print(songs[1])
print(songs[-1])
print(len(songs))

checks = ["Ok", "Ok", "Ok"]
checks.append("CRITICAL")

print(checks[0])
print(checks[2])
print(checks[-1])
print(len(checks))

#Quick Recap 

from rich import print

log = []   #empty list, The Guardian Log

print("[bold cyan]Guardian disk check[/]")

for i in range(3):
    reading = int(input("Enter free disk space %;"))
    log.append(reading)

    if reading < 10:
        print(f"[red]free, disk space LOW![/]")
    else:
        print(f"[green]✅ {reading}% free, OK[/]")

print(f"[cyan]Total checks: {len(log)}[/]")
print(f"[cyan]Latest reading: {log[-1]}%[/]")
print(f"[cyan]Full log: {log}[/]")
