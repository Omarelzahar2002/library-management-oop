# Author: Omar Elzahar | Python OOP Project | 2025

from db_helper import DBHelper
from models import Book, Member

def pretty_print_rows(rows):
    for r in rows:
        print(dict(r))

def main():
    db = DBHelper()

    print("---- Adding test books ----")
    id1 = db.insert_book("Introduction to AI", "Omar Elzahar", 2024)
    id2 = db.insert_book("Learning Python", "Mohaned Ahmed", 2013)
    print("added book ids:", id1, id2)

    print("\n---- Adding a test member ----")
    m1 = db.insert_member("Youssef Ishaq", "01001234567", "youssef.ishaq@gmail.com")
    print("added member id:", m1)

    print("\n---- All books ----")
    books = db.get_books()
    pretty_print_rows(books)

    print("\n---- All members ----")
    members = db.get_members()
    pretty_print_rows(members)

    print("\n---- Search by keyword 'Python' ----")
    found = db.find_books("Python")
    pretty_print_rows(found)

    db.close()

if __name__ == "__main__":
    main()
