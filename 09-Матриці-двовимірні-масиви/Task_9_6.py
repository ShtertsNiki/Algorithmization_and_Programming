rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

positive = 0
negative = 0
zeros = 0

for i in range(rows):
    for j in range(cols):
        val = matrix[i][j]
        if val > 0:
            positive += 1
        elif val < 0:
            negative += 1
        else:
            zeros += 1

print(f"positive {positive}, negative {negative}, zeros {zeros}")