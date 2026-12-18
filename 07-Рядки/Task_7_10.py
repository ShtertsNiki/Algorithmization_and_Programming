text = input()

max_char = ""
max_count = 0

for ch in text:
    if ch == " ":
        continue
    current_count = text.count(ch)
    if current_count > max_count:
        max_count = current_count
        max_char = ch

print(f"{max_char!r}, {max_count} times")