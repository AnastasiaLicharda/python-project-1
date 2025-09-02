name1 = 'Kate'
height1 = 1.70
weight1 = 90

name2 = 'Tom'
height2 = 1.90
weight2 = 90

name3 = 'Nancy'
height3 = 1.50
weight3 = 50

def bmi_calculator(name, height, weight):
    bmi = weight / (height ** 2)

    if bmi < 25:
        print(f"Человек {name} не имеет лишнего веса")
    else:
        print(f"Человек {name} имеет лишний вес")

    return f"Индекс массы тела человека {name}: {bmi}"

bmi1 = bmi_calculator(name1, height1, weight1)
bmi2 = bmi_calculator(name2, height2, weight2)
bmi3 = bmi_calculator(name3, height3, weight3)

print(bmi1)
print(bmi2)
print(bmi3)