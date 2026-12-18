class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_issued = False

    def show(self):
        status = "Book Is Issued" if self.is_issued else "Book Is Available"
        print(self.book_id, "-", self.title, "By", self.author, "|", status)


class Library:
    def __init__(self):
        self.books = []

    def _get_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def add_book(self):
        book_id = int(input("Enter The Book ID To Add It To Library: "))
        if self._get_book(book_id) is not None:
            print("A Different Book With Same ID Already Exists! Please Try Again")
            return
        title = input("Enter The Title Of The Book: ")
        author = input("Enter The Name Of The Author Of the Book: ")
        self.books.append(Book(book_id, title, author))
        print("Book Added To Library Successfully!")

    def issue(self):
        book_id = int(input("Enter The Book ID To Issue The Book: "))
        book = self._get_book(book_id)
        if book is None:
            print(f"Book With Book ID: {book_id} Was Not Found!")
        elif book.is_issued:
            print(f"Book With Book ID: {book_id} Is Already Issued!")
        else:
            book.is_issued = True
            print("The Book Was Successfully Issued!")

    def status(self):
        for book in self.books:
            book.show()