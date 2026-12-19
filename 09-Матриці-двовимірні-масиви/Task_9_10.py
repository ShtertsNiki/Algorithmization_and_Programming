m, k1 = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]

k2, n = map(int, input().split())
b = [list(map(int, input().split())) for _ in range(k2)]

if k1 != k2:
    print("error: incompatible sizes")
else:
    result = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            cell_sum = 0
            for t in range(k1):
                cell_sum += a[i][t] * b[t][j]
            result[i][j] = cell_sum
    print(result)