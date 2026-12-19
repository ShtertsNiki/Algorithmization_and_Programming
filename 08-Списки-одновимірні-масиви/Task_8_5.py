nums = list(map(int, input().split()))

reversed_list = []
for i in range(len(nums) - 1, -1, -1):
    reversed_list.append(nums[i])

print(reversed_list)