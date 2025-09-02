def create_2d_arr(m, n):
    return [[0 for _ in range(n)] for _ in range(m)]

print(create_2d_arr(2,3))

def create_2d_arr2(m, n):
    arr_2d = []

    for i in range(m):
        internal_arr = []

        for j in range(n):
            internal_arr.append(0)

        arr_2d.append(internal_arr)

    return arr_2d

print(create_2d_arr2(2,3))