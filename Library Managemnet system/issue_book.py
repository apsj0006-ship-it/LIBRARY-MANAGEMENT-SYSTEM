from utils import books, issued_books

def issue():
    book_name = input("Enter the book name: ").upper()
    
    if book_name in books:
        books.remove(book_name)
        issued_books.append(book_name)
        print("Book Issued successfully.")
    else:
        print("Book not available.")