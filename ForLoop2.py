names = ["Mike", "Tom", "Katy", "Alex"]

for element in names:
    print(element)

# 0, 1, 2, 3
for i in range(len(names)):
    for j in range(i+1):
        print(names[i])