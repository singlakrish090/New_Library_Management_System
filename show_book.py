from utils import books

def show_book():
    if len(books) == 0:
        print("No Books Available")
    else:
        print("\nAvailable Books are:")
        for book_id in books:
            print(book_id,"-",books[book_id])