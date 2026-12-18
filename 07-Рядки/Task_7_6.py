text = input()
target = input()

count = 0
indices = []

for i in range(len(text)):
    if text[i] == target:
        count += 1
        indices.append(str(i))

print(f"{count} times, indices {' '.join(indices)}")