nums = list(map(int, input().split()))

even_sum = 0
odd_sum = 0

for i in range(len(nums)):
    if i % 2 == 0:
        even_sum += nums[i]
    else:
        odd_sum += nums[i]

print(f"even indices {even_sum}, odd {odd_sum}")