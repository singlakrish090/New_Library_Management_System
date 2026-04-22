from utils import books, issued_books

def return_book():
    book_id = input("Enter Book ID to return: ").strip().upper()

    if book_id in issued_books:
        used_days = int(input("How many days book was kept: "))
        allowed_days = issued_books[book_id]["days"]

        fine = 0

        if used_days > allowed_days:
            late_days = used_days - allowed_days

            for i in range(1, late_days + 1):
                if i <= 7:
                    fine += 10
                elif i <= 14:
                    fine += 20
                else:
                    fine += 60

        books[book_id] = issued_books[book_id]["book_name"]
        del issued_books[book_id]

        print("Book returned successfully.")
        print("Fine = Rs", fine)

    else:
        print("This book was not issued.")