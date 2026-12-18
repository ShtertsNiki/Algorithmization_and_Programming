text = input()

words = text.split()
capitalized_words = []
abbreviation = ""

for word in words:
    capitalized_words.append(word.capitalize())
    abbreviation += word[0].upper()

result = " ".join(capitalized_words)
print(f'"{result}", {abbreviation}')