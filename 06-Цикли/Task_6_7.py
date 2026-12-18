n = int(input())

a = 0
b = 1
total_sum = 0
output = []

for _ in range(n):
    output.append(str(a))
    total_sum += a
    a, b = b, a + b

print(f"{' '.join(output)}, sum = {total_sum}")