readings = {"disk": 480, "ram": 8}
print(readings)
print(readings["disk"])

try:
    print(readings["cpu"])
except KeyError:
    print("No cpu reading yet")
        
readings["disk"] = 470
readings["cpu"] = 35
print(readings)

slices = 14
print(f"Extra: {slices % 4}")


for key in readings:
    print(f"{key}: {readings[key]}")

for key, value in readings.items():
    print(f"{key}: {value}")


print(readings.get("gpu",0))