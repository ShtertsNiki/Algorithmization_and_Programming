text = input()

result = ""
replacements = 0

for ch in text:
    if ch.isdigit():
        result += "#"
        replacements += 1
    else:
        result += ch

print(f'"{result}", replacements {replacements}')