a = ["first", 1, 2, 3, "second", 10, 20, "third", 15, 56, 70, "fourth", -50]

my_dict = {}
current_str = None

for element in a:
    if type(element) == str:
        my_dict[element] = []
        current_str = element
    else:
        my_dict[current_str].append(element)

print(my_dict)