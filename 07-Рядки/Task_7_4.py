text = input()

words = text.split()

if len(words) == 0:
    print('0 words, longest ""')
else:
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(f'{len(words)} words, longest "{longest}"')