temps = {"cpu": 60, "gpu": 75}
temps["cpu"] = 65
temps["fan"] = 30
print(temps.get("cpu" , 0))

for key, value in temps.items():
    print(f"{key} is {value}")