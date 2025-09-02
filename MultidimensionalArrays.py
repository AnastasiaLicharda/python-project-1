arr_2d = [[1,2,3], [4,5,6], [7,8,9]]

print(arr_2d[1][1])
print(arr_2d[0][2])

def print_matrix(arr_2d):
    for i in range(len(arr_2d)):
        for j in range(len(arr_2d[i])):
            print(arr_2d[i][j], end=' ')
        print()

print_matrix(arr_2d)