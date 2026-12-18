n = int(input())

digit_count = 0
even_count = 0

while n > 0:
    digit = n % 10
    digit_count += 1
    if digit % 2 == 0:
        even_count += 1
    n //= 10

print(f"digits = {digit_count}, even = {even_count}")