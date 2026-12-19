rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

row_sums = []
for i in range(rows):
    current_row_sum = 0
    for j in range(cols):
        current_row_sum += matrix[i][j]
    row_sums.append(str(current_row_sum))

col_sums = []
for j in range(cols):
    current_col_sum = 0
    for i in range(rows):
        current_col_sum += matrix[i][j]
    col_sums.append(str(current_col_sum))

print(f"rows: {' '.join(row_sums)}")
print(f"columns: {' '.join(col_sums)}")