a = ["Hey", "Hello", "Goodbye"]

for element in a:
    print(element)

b = [20, 30, 50, 60]

total_sum = 0

for num in b:
    total_sum += num

print(total_sum)

c = list(range(1, 10))
print(c)

total_sum2 = 0

for num in c:
    total_sum2 += num

print(total_sum2)

total_sum3 = 0

for i in range(1,100):
    if i % 3 == 0 or i % 5 == 0:
        total_sum3 += i

print(total_sum3)

def my_function(n, k):
    sum_of_even = 0
    if n <= 20:
        for el in range(1, n+1):
            if el % 2 == 0:
                el **= k
                sum_of_even += el

        return sum_of_even
    else:
        return 0