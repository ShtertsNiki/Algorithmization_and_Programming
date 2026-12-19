nums = list(map(int, input().split()))

n = len(nums)

if n == 0:
    print("sum 0, product 0, n=0, mean 0.00")
else:
    total_sum = 0
    product = 1
    for x in nums:
        total_sum += x
        product *= x
    mean = total_sum / n
    print(f"sum {total_sum}, product {product}, n={n}, mean {mean:.2f}")