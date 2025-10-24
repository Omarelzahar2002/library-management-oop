# Author: Omar Elzahar | Python OOP Project | 2025

import tkinter as tk
from tkinter import ttk
from gui_books import BookGUI
from gui_members import MemberGUI

class MainGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("800x500")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True)
        footer = tk.Label(self.root, text="Developed by Omar Elzahar", font=("Arial", 9), fg="gray")
        footer.pack(side="bottom", pady=3)


        # Books tab
        frame_books = ttk.Frame(notebook)
        notebook.add(frame_books, text="Books")
        BookGUI(frame_books)

        # Members tab
        frame_members = ttk.Frame(notebook)
        notebook.add(frame_members, text="Members")
        MemberGUI(frame_members)

if __name__ == "__main__":
    root = tk.Tk()
    app = MainGUI(root)
    root.mainloop()
