text = input()
k = int(input())

encrypted = ""

for ch in text:
    if 'a' <= ch <= 'z':
        shifted = (ord(ch) - ord('a') + k) % 26 + ord('a')
        encrypted += chr(shifted)
    elif 'A' <= ch <= 'Z':
        shifted = (ord(ch) - ord('A') + k) % 26 + ord('A')
        encrypted += chr(shifted)
    else:
        encrypted += ch

print(f'"{encrypted}"')