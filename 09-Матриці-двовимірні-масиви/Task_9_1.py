rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

total_sum = 0
max_val = matrix[0][0]
max_pos = (0, 0)
min_val = matrix[0][0]
min_pos = (0, 0)

for i in range(rows):
    for j in range(cols):
        val = matrix[i][j]
        total_sum += val
        if val > max_val:
            max_val = val
            max_pos = (i, j)
        if val < min_val:
            min_val = val
            min_pos = (i, j)

print(f"max={max_val} ({max_pos[0]},{max_pos[1]}), min={min_val} ({min_pos[0]},{min_pos[1]}), sum={total_sum}")