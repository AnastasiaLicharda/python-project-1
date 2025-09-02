# [20, 16, 12, 8, 4]
# 10 to 2, only even, from bigger to smaller

range_list = [num*2 for num in range(10, 1, -2)]

print(range_list)

words = ['hello', 'hey', 'goodbye', 'guitar', 'piano']

words_filtered_dot = [word + '.' for word in words if len(word)>5]

print(words_filtered_dot)