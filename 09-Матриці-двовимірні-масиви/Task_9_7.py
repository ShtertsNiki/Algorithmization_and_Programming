rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]
r1, r2 = map(int, input().split())
c1, c2 = map(int, input().split())

matrix[r1], matrix[r2] = matrix[r2], matrix[r1]

for i in range(rows):
    matrix[i][c1], matrix[i][c2] = matrix[i][c2], matrix[i][c1]

for row in matrix:
    for val in row:
        print(f"{val:4d}", end="")
    print()