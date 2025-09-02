d = {}
d1 = dict()

d = {"Alex":25, "Petr":37}

print(d)
print(len(d))

d["Kate"] = 18

print(d)

print(d["Petr"])
print(d["Alex"])

d["Kate"] = 24
print(d["Kate"])

print()

for k, v in d.items():
    print(k)
    print(v)

for key, value in d.items():
    print("Key: " + str(key) + ", value: " + str(value))