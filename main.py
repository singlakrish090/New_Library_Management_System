from add_book import add_book
from show_book import show_book
from issue_book import issue_book
from return_book import return_book

def library():

    choice = 0

    while choice != 5:

        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except:
            print("Please enter numbers only.")
            continue

        if choice == 1:
            add_book()

        elif choice == 2:
            show_book()

        elif choice == 3:
            issue_book()

        elif choice == 4:
            return_book()

        elif choice == 5:
            print("Thank You")

        else:
            print("Invalid Choice")

library()