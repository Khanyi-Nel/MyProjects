import random
import string

def generate_password(length):
    # Characters to use
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special_chars = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    # Ensure at least one of each type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Fill the rest randomly
    all_chars = uppercase + lowercase + digits + special_chars
    password += [random.choice(all_chars) for _ in range(length - 4)]

    # Shuffle
    random.shuffle(password)

    return "".join(password)

# Ask user for password length
while True:
    try:
        length = int(input("Enter password length (8-100): "))
        if 8 <= length <= 100:
            print("Generated password:", generate_password(length))
            break
        else:
            print("Length must be between 8 and 100")
    except ValueError:
        print("Please enter a number")

import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password(length):
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special_chars = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_chars)
    ]
    all_chars = uppercase + lowercase + digits + special_chars
    password += [random.choice(all_chars) for _ in range(length - 4)]
    random.shuffle(password)
    return "".join(password)

def generate():
    try:
        length = int(length_entry.get())
        if length < 8 or length > 100:
            messagebox.showerror("Error", "Length must be 8-100")
            return
        pwd = generate_password(length)
        password_var.set(pwd)
    except ValueError:
        messagebox.showerror("Error", "Enter a number")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Password Length (8-100):").pack()
length_entry = tk.Entry(root)
length_entry.pack()

tk.Button(root, text="Generate", command=generate).pack()

password_var = tk.StringVar()
tk.Entry(root, textvariable=password_var, width=50).pack()

tk.Button(root, text="Copy to Clipboard", command=copy_password).pack()

root.mainloop()
