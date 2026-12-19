from datetime import datetime


class BookError(Exception):
    """Raised when a library operation cannot be completed."""


class Book:
    """Represents a single book and its circulation state."""

    def __init__(self, book_id: int, title: str, author: str) -> None:
        self.book_id = book_id
        self.title = title.strip()
        self.author = author.strip()
        self.is_issued = False
        self.issued_to: str | None = None
        self.issued_on: str | None = None

    def mark_issued(self, borrower: str) -> None:
        if self.is_issued:
            raise BookError(f"Book ID {self.book_id} is already issued to {self.issued_to}.")
        self.is_issued = True
        self.issued_to = borrower.strip()
        self.issued_on = datetime.now().strftime("%Y-%m-%d %H:%M")

    def mark_returned(self) -> None:
        if not self.is_issued:
            raise BookError(f"Book ID {self.book_id} is already available.")
        self.is_issued = False
        self.issued_to = None
        self.issued_on = None

    def format_row(self) -> str:
        if self.is_issued:
            status = f"ISSUED to {self.issued_to} ({self.issued_on})"
        else:
            status = "AVAILABLE"
        return f"[{self.book_id}] {self.title} — {self.author} | {status}"

    def show(self) -> None:
        print(self.format_row())


class Library:
    """Manages a collection of Book objects and circulation rules."""

    def __init__(self, name: str = "City Library") -> None:
        self.name = name
        self.books: list[Book] = []

    def _find_book(self, book_id: int) -> Book | None:
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def add_book(self, book_id: int, title: str, author: str) -> Book:
        if self._find_book(book_id) is not None:
            raise BookError(f"A book with ID {book_id} already exists.")
        book = Book(book_id, title, author)
        self.books.append(book)
        return book

    def issue_book(self, book_id: int, borrower: str) -> Book:
        book = self._find_book(book_id)
        if book is None:
            raise BookError(f"No book found with ID {book_id}.")
        if not borrower.strip():
            raise BookError("Borrower name cannot be empty.")
        book.mark_issued(borrower)
        return book

    def return_book(self, book_id: int) -> Book:
        book = self._find_book(book_id)
        if book is None:
            raise BookError(f"No book found with ID {book_id}.")
        book.mark_returned()
        return book

    def search_books(self, keyword: str) -> list[Book]:
        needle = keyword.strip().lower()
        return [
            book
            for book in self.books
            if needle in book.title.lower() or needle in book.author.lower()
        ]

    def summary(self) -> dict[str, int]:
        total = len(self.books)
        issued = sum(1 for book in self.books if book.is_issued)
        return {
            "total": total,
            "issued": issued,
            "available": total - issued,
        }

    def status(self) -> None:
        print(f"\n=== {self.name} Catalog ===")
        if not self.books:
            print("No books in the library yet.")
            return
        for book in self.books:
            book.show()
        stats = self.summary()
        print(
            f"Summary -> Total: {stats['total']} | "
            f"Available: {stats['available']} | Issued: {stats['issued']}"
        )


def prompt_int(label: str) -> int:
    while True:
        raw = input(label).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid whole number.")


def main() -> None:
    library = Library("Central Public Library")

    while True:
        print(
            "\n1. Add Book  2. Issue Book  3. Return Book  "
            "4. Search Books  5. Show Status  6. Exit"
        )
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                book_id = prompt_int("Enter Book ID: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                book = library.add_book(book_id, title, author)
                print(f"Added: {book.format_row()}")

            elif choice == "2":
                book_id = prompt_int("Enter Book ID to issue: ")
                borrower = input("Enter Borrower Name: ")
                book = library.issue_book(book_id, borrower)
                print(f"Issued: {book.format_row()}")

            elif choice == "3":
                book_id = prompt_int("Enter Book ID to return: ")
                book = library.return_book(book_id)
                print(f"Returned: {book.format_row()}")

            elif choice == "4":
                keyword = input("Search title or author: ")
                matches = library.search_books(keyword)
                if not matches:
                    print("No matching books found.")
                else:
                    for book in matches:
                        book.show()

            elif choice == "5":
                library.status()

            elif choice == "6":
                print("Goodbye.")
                break

            else:
                print("Invalid option. Choose 1-6.")

        except BookError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
