# Author: Omar Elzahar | Python OOP Project | 2025

import sqlite3
from typing import List, Optional

class DBHelper:
    def __init__(self, dbname: str = "library.db"):
        self.dbname = dbname
        self.conn = sqlite3.connect(self.dbname)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS books (
                book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT,
                year INTEGER,
                status TEXT DEFAULT 'available'
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS members (
                member_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT,
                email TEXT
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS loans (
                loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                member_id INTEGER NOT NULL,
                loan_date TEXT,
                due_date TEXT,
                return_date TEXT,
                FOREIGN KEY (book_id) REFERENCES books(book_id),
                FOREIGN KEY (member_id) REFERENCES members(member_id)
            )
        ''')
        self.conn.commit()

    def insert_book(self, title: str, author: str = "", year: Optional[int] = None) -> int:
        c = self.conn.cursor()
        c.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
        self.conn.commit()
        return c.lastrowid

    def get_books(self):
        c = self.conn.cursor()
        c.execute("SELECT * FROM books")
        return c.fetchall()

    def find_books(self, keyword: str):
        c = self.conn.cursor()
        q = f"%{keyword}%"
        c.execute("SELECT * FROM books WHERE title LIKE ? OR author LIKE ?", (q, q))
        return c.fetchall()

    def update_book(self, book_id: int, title: str, author: str, year: Optional[int], status: str):
        c = self.conn.cursor()
        c.execute("UPDATE books SET title=?, author=?, year=?, status=? WHERE book_id=?", 
                  (title, author, year, status, book_id))
        self.conn.commit()

    def delete_book(self, book_id: int):
        c = self.conn.cursor()
        c.execute("DELETE FROM books WHERE book_id=?", (book_id,))
        self.conn.commit()

    def insert_member(self, name: str, phone: str = "", email: str = "") -> int:
        c = self.conn.cursor()
        c.execute("INSERT INTO members (name, phone, email) VALUES (?, ?, ?)", (name, phone, email))
        self.conn.commit()
        return c.lastrowid

    def get_members(self):
        c = self.conn.cursor()
        c.execute("SELECT * FROM members")
        return c.fetchall()

    def update_member(self, member_id: int, name: str, phone: str, email: str):
        c = self.conn.cursor()
        c.execute("UPDATE members SET name=?, phone=?, email=? WHERE member_id=?", 
                  (name, phone, email, member_id))
        self.conn.commit()

    def delete_member(self, member_id: int):
        c = self.conn.cursor()
        c.execute("DELETE FROM members WHERE member_id=?", (member_id,))
        self.conn.commit()

    def insert_loan(self, book_id: int, member_id: int, loan_date: str = "", due_date: str = "") -> int:
        c = self.conn.cursor()
        c.execute("INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES (?, ?, ?, ?)", 
                  (book_id, member_id, loan_date, due_date))
        c.execute("UPDATE books SET status='borrowed' WHERE book_id=?", (book_id,))
        self.conn.commit()
        return c.lastrowid

    def return_loan(self, loan_id: int, return_date: str = ""):
        c = self.conn.cursor()
        c.execute("UPDATE loans SET return_date=? WHERE loan_id=?", (return_date, loan_id))
        c.execute("SELECT book_id FROM loans WHERE loan_id=?", (loan_id,))
        row = c.fetchone()
        if row:
            book_id = row["book_id"]
            c.execute("UPDATE books SET status='available' WHERE book_id=?", (book_id,))
        self.conn.commit()

    def get_loans(self):
        c = self.conn.cursor()
        c.execute("SELECT * FROM loans")
        return c.fetchall()

    def close(self):
        self.conn.close()
