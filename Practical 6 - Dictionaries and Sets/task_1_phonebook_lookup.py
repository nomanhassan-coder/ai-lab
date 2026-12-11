phonebook = {
    "Amina": "555-0101",
    "Bilal": "555-0102",
    "Sara": "555-0103",
}

name = input("Name to look up: ").strip()
number = phonebook.get(name.casefold().title())
if number is None:
    print("Name not found.")
else:
    print(f"{name}: {number}")
