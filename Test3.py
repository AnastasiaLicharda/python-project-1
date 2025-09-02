my_list = [1, 1, 2, 5, 10, 10, 10] # find sum of distinct numbers

my_set = set(my_list)

result = 0
for element in my_set:
    result += element

print(result)

print(sum(my_set))

def my_function(input_set, input_list):
    return set(input_list).issubset(input_set)

print(my_function({1,2,5,10,4,'hello'}, [5,4,1,'hello']))

def my_function1(input_set, input_list):
    return input_set.issuperset(set(input_list))

print(my_function1({1,2,5,10,4,'hello'}, [5,4,1,'hello']))

def my_function2(input_set, input_list):
    return set(input_list).intersection(input_set) == set(input_list)

print(my_function2({1,2,5,10,4,'hello'}, [5,4,1,'hello']))

print(my_function({1,2}, [5]))
print(my_function1({1,2}, [5]))
print(my_function2({1,2}, [5]))

def my_function3(input_set, input_list):
    if len(input_list) > len(input_set):
        return False

    for list_element in input_list:
        if list_element not in input_set:
            return False

    return True

print(my_function3({1,2,5,10,4,'hello'}, [5,4,1,'hello']))
print(my_function3({1,2}, [5]))