import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password(length):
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

    # Shuffle the password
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
        messagebox.showerror("Error", "Enter a valid number")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# Create GUI window
root = tk.Tk()
root.title("Password Generator")

tk.Label(root, text="Password Length (8-100):").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack(pady=5)

tk.Button(root, text="Generate Password", command=generate).pack(pady=5)

password_var = tk.StringVar()
tk.Entry(root, textvariable=password_var, width=50).pack(pady=5)

tk.Button(root, text="Copy to Clipboard", command=copy_password).pack(pady=5)

root.mainloop()

