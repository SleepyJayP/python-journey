from rich import print

hours_of_sleep = int(input("How many hours of sleep did you get? "))

if hours_of_sleep >= 8:
    print("[green]Fully charged! Let's code [/]")
elif hours_of_sleep >= 5:
    print("[yellow]Running on Adderall and techno[/]")
else:
    print("[red]Go to bed, Jhordan [/]")

print(15 / 3)
print(15 % 4)
print(20 % 6)
name = "Jhordan"
print(name == "Jhordan")