text = input()

cleaned = ""
for ch in text:
    if ch.isalnum():
        cleaned += ch.lower()

if cleaned == cleaned[::-1]:
    print("yes")
else:
    print("no")