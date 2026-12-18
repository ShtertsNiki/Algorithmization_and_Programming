n = int(input())

factorial = 1
total_sum = 0

for i in range(1, n + 1):
    factorial *= i
    total_sum += factorial

print(f"{n}! = {factorial}, sum = {total_sum}")