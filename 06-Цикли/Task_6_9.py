import math

n = int(input())

prime_count = 0
output = []

for num in range(2, n + 1):
    is_prime = True
    limit = int(math.sqrt(num))
    for i in range(2, limit + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        output.append(str(num))
        prime_count += 1

print(f"{' '.join(output)} ({prime_count} numbers)")