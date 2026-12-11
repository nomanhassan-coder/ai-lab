words = input("Enter words separated by spaces: ").split()
sorted_words = sorted(words, key=lambda word: (word[-1].casefold(), word.casefold()))
print("Sorted by last letter:", *sorted_words)
