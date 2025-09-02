# функция - блок кода / блок инструкций

# однострочный комментарий

"""" многострочный комментарий """
''' многострочный комментарий '''

def function1(): # объявление функции с помощью слова def
    print("Hello1")
    print("Hello2")

print("Hello from outside")

function1() # вызов функции

def function2(x): # x - аргумент функции
    return 2 * x

a = function2(5)
print(a)

def sum(x, y):
    return x + y

b = sum(2,5)
print(b)

def function3(some_argument):
    print(some_argument)

function3("Hello")

def function4():
    return 5

print(function4())
print(function3(123)) # возвращает None, т.к. сама функция ничего не возвращает (нет return внутри функции)

def area(a, b):
    return a * b

def is_even(a):
    return a % 2 == 0

print(area(2,5))
print(is_even(5))