text = input()

if len(text) == 0:
    print('0, "", "", ""')
else:
    length = len(text)
    first_char = text[0]
    last_char = text[-1]
    reversed_text = text[::-1]
    print(f'{length}, {first_char!r}, {last_char!r}, "{reversed_text}"')