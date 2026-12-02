books = []

def add_book():
    title = input("Enter book title: ")
    books.append({"title": title, "available": True})
    print("Book added successfully!")

def show_books():
    if not books:
        print("No books available.")
        return

    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(book["title"], "-", status)

def search_book():
    title = input("Enter book title to search: ").lower()

    found = False

    for book in books:
        if title in book["title"].lower():
            print("Found:", book["title"])
            found = True

    if not found:
        print("Book not found.")

def borrow_book():
    title = input("Enter book title: ").lower()

    for book in books:
        if book["title"].lower() == title:
            if book["available"]:
                book["available"] = False
                print("Book borrowed successfully!")
            else:
                print("This book is already borrowed.")
            return

    print("Book not found.")

def return_book():
    title = input("Enter book title: ").lower()

    for book in books:
        if book["title"].lower() == title:
            if not book["available"]:
                book["available"] = True
                print("Book returned successfully!")
            else:
                print("This book is already available.")
            return

    print("Book not found.")

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add book")
    print("2. Show books")
    print("3. Search book")
    print("4. Borrow book")
    print("5. Return book")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
