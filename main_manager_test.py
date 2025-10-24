# Author: Omar Elzahar | Python OOP Project | 2025

# main_manager_test.py
from db_helper import DBHelper
from library_manager import BookManager

def pretty(rows):
    for r in rows:
        print(dict(r))

def main():
    db = DBHelper()
    bm = BookManager(db)

    print("Adding test book...")
    bid = bm.add("Test Driven Development", "Kent Beck", 2003)
    print("Added id:", bid)

    print("\nAll books now:")
    pretty(bm.get_all())

    print("\nSearch 'Python':")
    pretty(bm.find("Python"))

    print("\nReport (polymorphism demo):")
    print(bm.report())

    db.close()

if __name__ == "__main__":
    main()
