limits = (20, 50)
print(limits[0])
print(limits[1])

try:
    limits[0] = 10
    print("Changed it!")
except TypeError:
    print("Limits are locked.")

critical, warning = limits
print(f"Warn me at {warning} GB")

name, free = ("Mac", 480)
print(f"{name} has {free} GB")

a = (5)
b = (5,)
print(type(a))
print(type(b))

c = ("disk",)
d = ("disk")
print(type(c))
print(type(d))
