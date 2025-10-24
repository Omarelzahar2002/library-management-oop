# Author: Omar Elzahar | Python OOP Project | 2025

from dataclasses import dataclass
from typing import Optional

@dataclass
class Book:
    book_id: Optional[int]
    _title: str
    _author: str = ""
    year: Optional[int] = None
    _status: str = "available"

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, val):
        self._title = val

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, val):
        self._author = val

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, val):
        self._status = val

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self._title,
            "author": self._author,
            "year": self.year,
            "status": self._status
        }


@dataclass
class Member:
    member_id: Optional[int]
    _name: str
    phone: str = ""
    email: str = ""

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        self._name = val

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self._name,
            "phone": self.phone,
            "email": self.email
        }


@dataclass
class Loan:
    loan_id: Optional[int]
    book_id: int
    member_id: int
    loan_date: str = ""
    due_date: str = ""
    return_date: str = ""

    def to_dict(self):
        return {
            "loan_id": self.loan_id,
            "book_id": self.book_id,
            "member_id": self.member_id,
            "loan_date": self.loan_date,
            "due_date": self.due_date,
            "return_date": self.return_date
        }
