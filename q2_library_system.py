

# Function to add a book
def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)


# Function to borrow a book
def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog:
        if book_id not in borrowed_books:
            borrowed_books.append(book_id)
            print("Book", book_id, "borrowed successfully.")
        else:
            print("Book already borrowed.")
    else:
        print("Book ID not found.")


# Function to return a book
def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("Book", book_id, "returned successfully.")
    else:
        print("Book was not borrowed.")


# Function to register member
def register_member(members, member_id):
    members.add(member_id)


# Function to show available books
def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")
    for book_id in catalog:
        if book_id not in borrowed_books:
            title, author, year = catalog[book_id]
            print(book_id, "-", title, "-", author, "-", year)


def main():

    catalog = {}
    borrowed_books = []
    members = set()

    # Add 4 books
    add_book(catalog, 101, "Python Basics", "John", 2022)
    add_book(catalog, 102, "Data Science", "Alice", 2021)
    add_book(catalog, 103, "Machine Learning", "Bob", 2020)
    add_book(catalog, 104, "AI Fundamentals", "David", 2023)

    # Register members
    register_member(members, 1)
    register_member(members, 2)
    register_member(members, 2)   # Duplicate
    register_member(members, 3)

    print("Members:", members)

    # Borrow books
    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 103)

    # Return one book
    return_book(borrowed_books, 101)

    # Display available books
    show_available(catalog, borrowed_books)


main()