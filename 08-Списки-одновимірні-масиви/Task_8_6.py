nums = list(map(int, input().split()))

id_before = id(nums)
n = len(nums)

for i in range(n // 2):
    nums[i], nums[n - 1 - i] = nums[n - 1 - i], nums[i]

id_after = id(nums)

print(nums)
print(f"same list object: {id_before == id_after}")