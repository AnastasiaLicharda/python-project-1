a = 3
b = 2

if a < b:
    print("a меньше чем b")
else:
    print("a либо больше чем b, либо равно b")

print('Вне блока if-else')

e = 7
f = 8

if e < f:
    print("e меньше чем f")
elif e == f:
    print("e равно f")
else:
    print("e больше чем f")

g = 7
h = 8

if g < h:
    print("g меньше чем h")
else:
    if g == h:
        print("g равно h")
    else:
        print("g больше чем h")