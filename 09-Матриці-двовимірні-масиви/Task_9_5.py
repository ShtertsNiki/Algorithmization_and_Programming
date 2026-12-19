rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

above_sum = 0
below_sum = 0

for i in range(rows):
    for j in range(cols):
        if j > i:
            above_sum += matrix[i][j]
        elif i > j:
            below_sum += matrix[i][j]

print(f"above = {above_sum}, below = {below_sum}")