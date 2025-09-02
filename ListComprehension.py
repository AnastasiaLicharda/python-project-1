a = [1,2,3,4,5]

b = []

for num in a:
    b.append(num * 2)

print(b)

# генератор списков - list comprehension
c = [num*2 for num in a]

print(c)

e = [num*3 for num in range(1,6)]

print(e)

d = [1,10,12,4,3,20,55]

d_filtered = []

for num in d:
    if num < 10:
        d_filtered.append(num)

print(d_filtered)

d_filtered2 = [num for num in d if num < 10]

print(d_filtered2)

d_filtered_squared = [num**2 for num in d if num < 10]

print(d_filtered_squared)

words = ['hello', 'hey', 'goodbye', 'guitar', 'piano']

words_filtered = [word for word in words if len(word) < 6]

print(words_filtered)