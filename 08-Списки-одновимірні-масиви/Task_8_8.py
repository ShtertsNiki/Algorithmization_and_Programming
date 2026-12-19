nums = list(map(int, input().split()))
k = int(input())

if len(nums) > 0:
    k = k % len(nums)
    shifted = nums[k:] + nums[:k]
else:
    shifted = []

print(shifted)