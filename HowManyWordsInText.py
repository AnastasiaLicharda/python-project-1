my_text = "Hi how are you i am fine and you i am too bye see you soon"

my_dict = {}

for word in my_text.split():
    if word in my_dict:
        my_dict[word] = my_dict[word] + 1
    else:
        my_dict[word] = 1

print(my_dict)

my_dict2 = {}

for word in my_text.split():
    my_dict2[word] = my_dict2.get(word, 0) + 1

print(my_dict2)