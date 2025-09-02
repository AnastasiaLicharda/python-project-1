a = [3, 5, 20]
print(a)

a.append(15)
print(a)

a.append("Hi!")
print(a)

a.append([5,6])
print(a)

a.pop()
a.pop()
print(a)

print(a[0])
print(a[3])

a[0] = 100
print(a)

a.pop(2)
print(a)

b = ["Hello", "Goodbye", "Hey"]

temp = b[0]
b[0] = b[2]
b[2] = temp
print(b)

b[0], b[2] = b[2], b[0] # красиво поменять местами значения в списке
print(b)

