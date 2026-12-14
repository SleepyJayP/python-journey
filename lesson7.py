from rich import print

# for loop
for i in reversed(range(1, 11)):
    print(f"[cyan]Drop {i} [/]")

# while loop
countdown = 3
while countdown > 0:
    print(f"[yellow]{countdown}...[/]")
    countdown = countdown - 1
print("[bold magenta]Let's go![/]")    


n = 2
while n > 0:
    print("Beat")
    n = n - 1
