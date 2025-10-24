# Library Management System (Python OOP + Tkinter)

###  Developed by: **Omar Elzahar**
**Date:** October 2025  
**Language:** Python 3  
**Database:** SQLite  
**GUI Framework:** Tkinter  

---

##  Overview
This project is a **Library Management System** built entirely in **Python**, showcasing the main principles of **Object-Oriented Programming (OOP)**.  
It provides a full desktop-based interface to manage both **Books** and **Members** through a clean and simple **Tkinter GUI**.

---

##  Features
-  Add / Edit / Delete / Search Books  
-  Add / View Members  
-  Integrated with SQLite database (`library.db`)  
-  Applied all major OOP concepts:
  - **Encapsulation**
  - **Abstraction**
  - **Inheritance**
  - **Polymorphism**
-  User-friendly interface with organized tabs (Books / Members)

---

##  Project Structure
OOP/
├── db_helper.py # Database handler (CRUD operations)
├── models.py # Book, Member, Loan classes
├── library_manager.py # Abstract base class + BookManager class
├── gui_books.py # Books management GUI
├── gui_members.py # Members management GUI
├── main_gui.py # Main interface with tabs
└── README.md # Project documentation

---

##  How to Run
1. Make sure you have **Python 3.10+** installed.  
2. Open the project folder in VS Code or any IDE.  
3. Run the main file:
   ```bash
   python main_gui.py

   The main window will open with two tabs:

Books: Add / Edit / Delete / View

Members: Add / View

