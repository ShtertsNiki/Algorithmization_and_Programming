import math

n = int(input())

if n <= 1:
    print("neither prime nor composite")
else:
    is_prime = True
    limit = int(math.sqrt(n))
    for i in range(2, limit + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print("prime")
    else:
        print("composite")