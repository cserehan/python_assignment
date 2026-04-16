"""Create a Library Management System with the following mechanisms:
a) Design classes for Book, Member, and Library.
b) Implement methods for adding books, lending books to members, returning books, and displaying book
information.
C) Create a menu-driven interface for the library management system"""


# Library Management System

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        self.books[book_id] = Book(book_id, title, author)
        print("Book added.")

    def add_member(self):
        member_id = input("Enter Member ID: ")
        name = input("Enter Member Name: ")
        self.members[member_id] = Member(member_id, name)
        print("Member added.")

    def lend_book(self):
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]

            if book.available:
                book.available = False
                member.borrowed_books.append(book)
                print("Book lent successfully.")
            else:
                print("Book not available.")
        else:
            print("Invalid Book ID or Member ID.")

    def return_book(self):
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        if book_id in self.books and member_id in self.members:
            book = self.books[book_id]
            member = self.members[member_id]

            if book in member.borrowed_books:
                book.available = True
                member.borrowed_books.remove(book)
                print("Book returned successfully.")
            else:
                print("This member did not borrow this book.")
        else:
            print("Invalid Book ID or Member ID.")

    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books.values():
                status = "Available" if book.available else "Not Available"
                print(book.book_id, book.title, book.author, status)


# Menu Driven Program
library = Library()

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Lend Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        library.add_book()
    elif choice == '2':
        library.add_member()
    elif choice == '3':
        library.lend_book()
    elif choice == '4':
        library.return_book()
    elif choice == '5':
        library.display_books()
    elif choice == '6':
        break
    else:
        print("Invalid choice")