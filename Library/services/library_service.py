#from Library.models.user import User
from Library.models import Book

# create libraryService
class libraryServices(User):
    # methods, add user, remove user, add book, remove book, return book, barrow book
    def __init__(self):
        self.books = {}
    def add_book(self,book_name,author_name):
        # creating objecting for book class
        new_book_id = len(self,books) + 1
        book = Book(book_id = new_book_id,
                    title = book_name,
                    author = author_name)
        # adding new book object
        self.books[new_book_id] = name
        return f"{book_name} added and bookid is {new_book_id}"

# Remove the books
    def remove_book(self, bookid:int):
        if bookid in self.books:
            book_obj = self.books[bookid]
            book_obj.is_available = False
            return "Book is Unavailable"
        return "Book id not found"

#barrowing the books
    def barrow_book(self,bookid:int):
        if bookid in self.books:
            # make it book is_available False
            book_obj = self.books[bookid]
            book_obj.is_available = False
            return f"Book barrowed successfully"
        return "Book id not found"

# Return books
    
# get available books