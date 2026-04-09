from tkinter import *
import sqlite3
import re

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY,
    name TEXT,
    phone TEXT,
    email TEXT
)
""")

conn.commit()
conn.close()

# ---------------- FUNCTIONS ----------------

def is_valid_phone(phone):
    return phone.isdigit()and len(phone)==10
def is_valid_email(email):
    pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)
# Add Contact

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()

    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
        (name, phone, email)
    )

    conn.commit()
    conn.close()

    # clear fields
    name_entry.delete(0, END)
    phone_entry.delete(0, END)
    email_entry.delete(0, END)

    view_contacts()


# View Contacts
def view_contacts():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()

    listbox.delete(0, END)

    for row in rows:
        listbox.insert(END, f"{row[0]} | {row[1]} - {row[2]}")

    conn.close()


# Delete Contact (STEP 8)
def delete_contact():
    selected = listbox.get(ACTIVE)

    if selected:
        contact_id = selected.split("|")[0].strip()

        conn = sqlite3.connect("contacts.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))

        conn.commit()
        conn.close()

        view_contacts()
    else:
        print("Select a contact first")


# ---------------- GUI ----------------

root = Tk()
root.title("Contacts App")
root.geometry("400x500")

# Input Fields
Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Phone").pack()
phone_entry = Entry(root)
phone_entry.pack()

Label(root, text="Email").pack()
email_entry = Entry(root)
email_entry.pack()

# Buttons
Button(root, text="Add Contact", command=add_contact).pack(pady=5)
Button(root, text="View Contacts", command=view_contacts).pack(pady=5)
Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

# Listbox
listbox = Listbox(root)
listbox.pack(fill=BOTH, expand=True)

root.mainloop()