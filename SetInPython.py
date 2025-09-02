a = set()

b = {1, 10, 5, 'hello'}

print(b)

a.add(1)
a.add(2)
a.add('hello')
a.add(10)

print(a)

for element in a:
    print(element)

my_list = [1, 2, 1, 2, 5, 'hello', 'hello']

my_set = set(my_list)

print(my_set)

my_list2 = list(my_set)

print(my_list2)

print(5 in my_set)

