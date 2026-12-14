from rich import print

def gurdian_banner(): 
    print("[bold cyan]🛡️ Guardian is running[/]")

def check_disk(free_space):
    if free_space < 10:
        print(f"[red]⚠️ {free_space}% free, LOW![/]")
    else:
        print(f"[green]✅{free_space}% free, OK[/]")

#lesson 9 part two, using print and return 

def percent_free(free_gb, total_gb):
    return free_gb / total_gb * 100

pct = percent_free(20, 250)
print(f"[cyan]Free space: {pct}%[/]")
check_disk(pct)

