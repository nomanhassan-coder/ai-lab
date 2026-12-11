word = input("Enter a word: ").strip().casefold()
frequencies = {}
for letter in word:
    frequencies[letter] = frequencies.get(letter, 0) + 1

for letter, count in sorted(frequencies.items()):
    print(f"{letter}: {count}")
