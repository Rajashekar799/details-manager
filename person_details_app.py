import tkinter as tk
from tkinter import messagebox
import sqlite3

# Database setup
def create_table():
    conn = sqlite3.connect('person_details.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS persons (
                    id INTEGER PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER,
                    email TEXT,
                    phone TEXT
                )''')
    conn.commit()
    conn.close()

def insert_person(id, name, age, email, phone):
    conn = sqlite3.connect('person_details.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO persons (id, name, age, email, phone) VALUES (?, ?, ?, ?, ?)",
                  (id, name, age, email, phone))
        conn.commit()
        messagebox.showinfo("Success", "Person details added successfully!")
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "ID already exists!")
    conn.close()

def retrieve_person(id):
    conn = sqlite3.connect('person_details.db')
    c = conn.cursor()
    c.execute("SELECT * FROM persons WHERE id=?", (id,))
    person = c.fetchone()
    conn.close()
    return person

# GUI
class PersonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Person Details Manager")

        # Add Person Frame
        self.add_frame = tk.Frame(root)
        self.add_frame.pack(pady=10)

        tk.Label(self.add_frame, text="Add Person").grid(row=0, column=0, columnspan=2)

        tk.Label(self.add_frame, text="ID:").grid(row=1, column=0)
        self.id_entry = tk.Entry(self.add_frame)
        self.id_entry.grid(row=1, column=1)

        tk.Label(self.add_frame, text="Name:").grid(row=2, column=0)
        self.name_entry = tk.Entry(self.add_frame)
        self.name_entry.grid(row=2, column=1)

        tk.Label(self.add_frame, text="Age:").grid(row=3, column=0)
        self.age_entry = tk.Entry(self.add_frame)
        self.age_entry.grid(row=3, column=1)

        tk.Label(self.add_frame, text="Email:").grid(row=4, column=0)
        self.email_entry = tk.Entry(self.add_frame)
        self.email_entry.grid(row=4, column=1)

        tk.Label(self.add_frame, text="Phone:").grid(row=5, column=0)
        self.phone_entry = tk.Entry(self.add_frame)
        self.phone_entry.grid(row=5, column=1)

        tk.Button(self.add_frame, text="Add", command=self.add_person).grid(row=6, column=0, columnspan=2)

        # Retrieve Person Frame
        self.retrieve_frame = tk.Frame(root)
        self.retrieve_frame.pack(pady=10)

        tk.Label(self.retrieve_frame, text="Retrieve Person").grid(row=0, column=0, columnspan=2)

        tk.Label(self.retrieve_frame, text="ID:").grid(row=1, column=0)
        self.retrieve_id_entry = tk.Entry(self.retrieve_frame)
        self.retrieve_id_entry.grid(row=1, column=1)

        tk.Button(self.retrieve_frame, text="Retrieve", command=self.retrieve_person).grid(row=2, column=0, columnspan=2)

        self.result_label = tk.Label(self.retrieve_frame, text="")
        self.result_label.grid(row=3, column=0, columnspan=2)

    def add_person(self):
        try:
            id = int(self.id_entry.get())
            name = self.name_entry.get()
            age = int(self.age_entry.get()) if self.age_entry.get() else None
            email = self.email_entry.get()
            phone = self.phone_entry.get()
            if not name:
                messagebox.showerror("Error", "Name is required!")
                return
            insert_person(id, name, age, email, phone)
            self.clear_add_fields()
        except ValueError:
            messagebox.showerror("Error", "Invalid input!")

    def retrieve_person(self):
        try:
            id = int(self.retrieve_id_entry.get())
            person = retrieve_person(id)
            if person:
                self.result_label.config(text=f"ID: {person[0]}\nName: {person[1]}\nAge: {person[2]}\nEmail: {person[3]}\nPhone: {person[4]}")
            else:
                self.result_label.config(text="Person not found!")
        except ValueError:
            messagebox.showerror("Error", "Invalid ID!")

    def clear_add_fields(self):
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

if __name__ == "__main__":
    create_table()
    root = tk.Tk()
    app = PersonApp(root)
    root.mainloop()
