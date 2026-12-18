n = int(input())

total_sum = 0
product = 1

while n > 0:
    digit = n % 10
    total_sum += digit
    product *= digit
    n //= 10

print(f"sum = {total_sum}, product = {product}")