names = input("Enter names separated by spaces: ").split()
uppercase_names = list(map(lambda name: name.upper(), names))
print("Uppercase:", *uppercase_names)
