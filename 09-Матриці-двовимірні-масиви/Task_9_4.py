rows, cols = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(rows)]

main_sum = 0
secondary_sum = 0

for i in range(rows):
    main_sum += matrix[i][i]
    secondary_sum += matrix[i][rows - 1 - i]

print(f"main = {main_sum}, secondary = {secondary_sum}")