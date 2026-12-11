text = input("Enter text: ")
vowel_count = sum(character.casefold() in "aeiou" for character in text)
print(f"Vowel count: {vowel_count}")
