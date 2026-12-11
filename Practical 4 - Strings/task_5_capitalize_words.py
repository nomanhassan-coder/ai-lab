sentence = input("Enter a sentence: ")
title_with_method = sentence.title()
title_manually = " ".join(word.capitalize() for word in sentence.split())

print(f"Using title(): {title_with_method}")
print(f"Without title(): {title_manually}")
