class Library:
    def __init__(self, books=None):
        self.books = [book.strip() for book in books or [] if book.strip()]

    def add_book(self, title):
        normalized_title = title.strip().casefold()
        if not normalized_title:
            return False
        if any(book.casefold() == normalized_title for book in self.books):
            return False
        self.books.append(title.strip())
        return True

    def remove_book(self, title):
        for book in self.books:
            if book.casefold() == title.strip().casefold():
                self.books.remove(book)
                return True
        return False

    def search(self, query):
        normalized_query = query.strip().casefold()
        return [book for book in self.books if normalized_query in book.casefold()]


library = Library(input("Starting books separated by commas: ").split(","))
added_title = input("Book to add: ").strip()
print(f"Added: {library.add_book(added_title)}")
removed_title = input("Book to remove: ").strip()
print(f"Removed: {library.remove_book(removed_title)}")
query = input("Search for: ").strip()
print("Matches:", ", ".join(library.search(query)) or "none")
