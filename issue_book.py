from utils import books, issued_books

def issue_book():
    book_id = input("Enter Book ID to issue: ").strip().upper()

    if book_id in books:
        student_name = input("Enter Student Name: ").strip().title()
        issue_date = input("Enter Issue Date (DD/MM/YYYY): ")
        days = int(input("Issued for how many days: "))

        issued_books[book_id] = {
            "book_name": books[book_id],
            "student_name": student_name,
            "issue_date": issue_date,
            "days": days
        }

        del books[book_id]

        print("Book issued successfully.")
        print("Late fine rules:")
        print("1st week = Rs10/day")
        print("2nd week = Rs20/day")
        print("3rd week = Rs60/day")
    else:
        print("Book not available.")