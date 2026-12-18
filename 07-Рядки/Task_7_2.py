text = input()

vowels_set = "aeiouAEIOU"
vowels = 0
consonants = 0
other = 0

for ch in text:
    if 'a' <= ch.lower() <= 'z':
        if ch in vowels_set:
            vowels += 1
        else:
            consonants += 1
    else:
        other += 1

print(f"vowels {vowels}, consonants {consonants}, other {other}")