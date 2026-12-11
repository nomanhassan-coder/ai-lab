word = input("Enter a word: ").strip()
normalized = word.casefold()
print(f"{word!r} is {'a palindrome' if normalized == normalized[::-1] else 'not a palindrome'}.")
