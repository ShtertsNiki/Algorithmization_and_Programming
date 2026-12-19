nums = list(map(int, input().split()))

result = []
removed = 0

for x in nums:
    if x < 0:
        removed += 1
    else:
        result.append(x)

print(f"{result}, removed {removed}")