# Author: Omar Elzahar | Python OOP Project | 2025

import tkinter as tk
from tkinter import ttk, messagebox
from db_helper import DBHelper

class MemberGUI:
    def __init__(self, root):
        self.db = DBHelper()
        self.root = root

        title_label = tk.Label(self.root, text="Library - Members", font=("Arial", 14, "bold"))
        title_label.pack(pady=5)

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()

        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.name_var, width=20).grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Phone:").grid(row=0, column=2, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.phone_var, width=15).grid(row=0, column=3, padx=5, pady=5)

        tk.Label(form_frame, text="Email:").grid(row=0, column=4, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.email_var, width=20).grid(row=0, column=5, padx=5, pady=5)

        tk.Button(form_frame, text="Add Member", command=self.add_member, bg="#4CAF50", fg="white").grid(row=0, column=6, padx=10)

        self.tree = ttk.Treeview(self.root, columns=("ID", "Name", "Phone", "Email"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone")
        self.tree.heading("Email", text="Email")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_members()

    def load_members(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        rows = self.db.get_members()
        for r in rows:
            self.tree.insert("", "end", values=(r["member_id"], r["name"], r["phone"], r["email"]))

    def add_member(self):
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()

        if not name:
            messagebox.showwarning("Warning", "Please enter the member name.")
            return

        try:
            self.db.insert_member(name, phone, email)
            self.load_members()
            self.name_var.set("")
            self.phone_var.set("")
            self.email_var.set("")
        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = MemberGUI(root)
    root.mainloop()
