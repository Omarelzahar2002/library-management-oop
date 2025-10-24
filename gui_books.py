# Author: Omar Elzahar | Python OOP Project | 2025

import tkinter as tk
from tkinter import ttk, messagebox
from db_helper import DBHelper

class BookGUI:
    def __init__(self, root):
        self.db = DBHelper()
        self.root = root

        title_label = tk.Label(self.root, text="Library - Books", font=("Arial", 14, "bold"))
        title_label.pack(pady=5)

        self.title_var = tk.StringVar()
        self.author_var = tk.StringVar()
        self.year_var = tk.StringVar()

        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Title:").grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.title_var, width=25).grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Author:").grid(row=0, column=2, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.author_var, width=25).grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Year:").grid(row=0, column=4, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.year_var, width=8).grid(row=0, column=5, padx=5, pady=5)

        tk.Button(form_frame, text="Add Book", command=self.add_book, bg="#4CAF50", fg="white").grid(row=0, column=6, padx=5)
        tk.Button(form_frame, text="Edit Book", command=self.edit_book, bg="#2196F3", fg="white").grid(row=0, column=7, padx=5)
        tk.Button(form_frame, text="Delete Book", command=self.delete_book, bg="#f44336", fg="white").grid(row=0, column=8, padx=5)

        self.tree = ttk.Treeview(self.root, columns=("ID", "Title", "Author", "Year", "Status"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Author", text="Author")
        self.tree.heading("Year", text="Year")
        self.tree.heading("Status", text="Status")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)
        self.selected_id = None

        self.load_books()

    def load_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        rows = self.db.get_books()
        for r in rows:
            self.tree.insert("", "end", values=(r["book_id"], r["title"], r["author"], r["year"], r["status"]))

    def add_book(self):
        title = self.title_var.get().strip()
        author = self.author_var.get().strip()
        year = self.year_var.get().strip()

        if not title:
            messagebox.showwarning("Warning", "Please enter the book title.")
            return

        try:
            year_val = int(year) if year else None
            self.db.insert_book(title, author, year_val)
            self.load_books()
            self.title_var.set("")
            self.author_var.set("")
            self.year_var.set("")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_row_select(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        if values:
            self.selected_id = values[0]
            self.title_var.set(values[1])
            self.author_var.set(values[2])
            self.year_var.set(values[3])

    def edit_book(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a book first.")
            return

        title = self.title_var.get().strip()
        author = self.author_var.get().strip()
        year = self.year_var.get().strip()

        if not title:
            messagebox.showwarning("Warning", "Title cannot be empty.")
            return

        try:
            year_val = int(year) if year else None
            self.db.update_book(self.selected_id, title, author, year_val, "available")
            self.load_books()
            self.title_var.set("")
            self.author_var.set("")
            self.year_var.set("")
            self.selected_id = None
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_book(self):
        if not self.selected_id:
            messagebox.showwarning("Warning", "Select a book to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this book?")
        if confirm:
            try:
                self.db.delete_book(self.selected_id)
                self.load_books()
                self.title_var.set("")
                self.author_var.set("")
                self.year_var.set("")
                self.selected_id = None
            except Exception as e:
                messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = BookGUI(root)
    root.mainloop()
