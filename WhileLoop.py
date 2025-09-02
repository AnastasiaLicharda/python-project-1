total = 0
for i in range(1,5):
    total += i

print(total)

total2 = 0
i1 = 0
while i1 < 5:
    total2 += i1
    i1 += 1

print(total2)

my_list = [7, 5, 4, 4, 3, 2, 1, -5, -10, -15]

total3 = 0
i2 = 0
while my_list[i2] > 0:
    total3 += my_list[i2]
    i2 += 1

print(total3)

total4 = 0
for element in my_list:
    if element <= 0:
        break

    total4 += element

print(total4)

total5 = 0
i3 = 0
while total5 < 10 and my_list[i3] > 0:
    total5 += my_list[i3]
    i3 += 1

print(total5)

i4 = 0
while True:
    if i4 == 100:
        break

    print(i4)
    i4 += 1

# найти сумму отрицательных чисел (начать отчет с конца)
my_list1 = [7, 5, 4, 4, 3, 2, 1, -5, -10, -13, -15, -18]

total6 = 0
i5 = len(my_list1) - 1

# решение с while
while my_list1[i5] < 0:
    total6 += my_list1[i5]
    i5 -= 1

print(total6)

# решение с for

total7 = 0

for element in my_list1:
    if element >= 0:
        continue

    total7 += element

print(total7)

total8 = 0

# reversed() - переворачивает лист
for element in reversed(my_list1):
    if element >= 0:
        break

    total8 += element

print(total8)

words = ["apple", "banana", "grape", "some other word", "stop", "hello"]

for element in words:
    if element == "stop":
        break
        
    print(element)

i6 = 0
while words[i6] != "stop":
    print(words[i6])
    i6 += 1