rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

matrix.sort(key=sum)

print(matrix)