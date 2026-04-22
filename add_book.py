from utils import books
def add_book():
    book_id = input("Enter Book ID: ").strip().upper()
    book_name=input("Enter Book name: ").strip().upper()
    
    if book_name in books:
        print("Book ID already exists.")
    else:
        books[book_id] = book_name
        print(f"Book '{book_name}' added successfully.")