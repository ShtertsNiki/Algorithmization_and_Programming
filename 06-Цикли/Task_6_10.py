n = int(input())

divisor_sum = 0

for i in range(1, n // 2 + 1):
    if n % i == 0:
        divisor_sum += i

if n > 0 and divisor_sum == n:
    print("perfect")
else:
    print("not perfect")