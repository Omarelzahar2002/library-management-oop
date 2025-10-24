# Author: Omar Elzahar | Python OOP Project | 2025

from abc import ABC, abstractmethod
from typing import List, Any
from db_helper import DBHelper

class LibraryManager(ABC):
    def __init__(self, db: DBHelper):
        self.db = db

    @abstractmethod
    def add(self, *args, **kwargs) -> Any:
        pass

    @abstractmethod
    def update(self, *args, **kwargs) -> Any:
        pass

    @abstractmethod
    def delete(self, *args, **kwargs) -> Any:
        pass

    @abstractmethod
    def get_all(self) -> List[Any]:
        pass

    @abstractmethod
    def find(self, keyword: str) -> List[Any]:
        pass

    # a method to demonstrate polymorphism (can be overridden)
    def report(self) -> str:
        return "Generic library manager report"

class BookManager(LibraryManager):
    def add(self, title: str, author: str = "", year: int = None) -> int:
        return self.db.insert_book(title, author, year)

    def update(self, book_id: int, title: str, author: str, year: int, status: str):
        return self.db.update_book(book_id, title, author, year, status)

    def delete(self, book_id: int):
        return self.db.delete_book(book_id)

    def get_all(self):
        return self.db.get_books()

    def find(self, keyword: str):
        return self.db.find_books(keyword)

    # override report to show books-specific info (polymorphism)
    def report(self) -> str:
        rows = self.get_all()
        count = len(rows)
        return f"Books count: {count}"
