a = ["first", 1, 2, 3, "second", 10, 20, "third", 15, 56, 70, "fourth", -50]

list_of_keys = []

for element in a:
    if isinstance(element, str):
        list_of_keys.append(element)

result = []
current_list = []

for element in a:
    if isinstance(element, int):
        current_list.append(element)
    else:
        if current_list:
            result.append(current_list)
            current_list = []

if current_list:
    result.append(current_list)

dictionary = {}

for element in range(len(list_of_keys)):
    dictionary[list_of_keys[element]] = result[element]

print(dictionary)