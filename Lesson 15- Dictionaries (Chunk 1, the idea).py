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
