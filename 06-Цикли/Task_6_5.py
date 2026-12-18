n = int(input())

divisor_count = 0
output = []

for i in range(1, n + 1):
    if n % i == 0:
        output.append(str(i))
        divisor_count += 1

print(f"{' '.join(output)} ({divisor_count} divisors)")