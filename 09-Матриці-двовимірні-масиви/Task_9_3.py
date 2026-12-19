rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

for j in range(cols):
    for i in range(rows):
        print(f"{matrix[i][j]:4d}", end="")
    print()