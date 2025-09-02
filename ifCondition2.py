name = "Tom"
height = 2
weight = 150

bmi = weight / (height ** 2)

print(f"индекс массы тела: {bmi}")

if bmi < 25:
    print(f"У {name} нет ожирения")
else:
    print(f"У {name} есть ожирение")

print(type(1<2))