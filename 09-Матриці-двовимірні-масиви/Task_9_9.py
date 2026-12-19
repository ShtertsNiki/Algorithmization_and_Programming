rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

rotated = [[0] * rows for _ in range(cols)]

for i in range(rows):
    for j in range(cols):
        rotated[j][rows - 1 - i] = matrix[i][j]

for row in rotated:
    for val in row:
        print(f"{val:4d}", end="")
    print()