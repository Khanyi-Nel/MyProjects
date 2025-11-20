import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import os

# -------------------- KEY HANDLING --------------------
KEY_FILE = "encryption.key"

def load_or_create_key():
    """Loads existing key or generates a new one if missing."""
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()

    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    return key

fernet = Fernet(load_or_create_key())


# -------------------- FILE FUNCTIONS --------------------
def select_file():
    """Open file dialog and add file path to input field."""
    filename = filedialog.askopenfilename(title="Select File")
    entry_file.delete(0, tk.END)
    entry_file.insert(0, filename)

def encrypt_file():
    file_path = entry_file.get()

    if not file_path:
        messagebox.showwarning("Missing File", "Please select a file first.")
        return

    if not os.path.exists(file_path):
        messagebox.showerror("Error", "Selected file does not exist.")
        return

    try:
        with open(file_path, "rb") as f:
            data = f.read()

        encrypted_data = fernet.encrypt(data)
        encrypted_file = file_path + ".encrypted"

        with open(encrypted_file, "wb") as f:
            f.write(encrypted_data)

        status_label.config(
            text=f"File encrypted:\n{encrypted_file}",
            fg="green"
        )

    except Exception as e:
        messagebox.showerror("Encryption Error", str(e))


def decrypt_file():
    file_path = entry_file.get()

    if not file_path:
        messagebox.showwarning("Missing File", "Please select a file first.")
        return

    if not os.path.exists(file_path):
        messagebox.showerror("Error", "Selected file does not exist.")
        return

    try:
        with open(file_path, "rb") as f:
            encrypted_data = f.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        # Determine output filename
        if file_path.endswith(".encrypted"):
            output_file = file_path.replace(".encrypted", "_decrypted.txt")
        else:
            output_file = file_path + "_decrypted.txt"

        with open(output_file, "wb") as f:
            f.write(decrypted_data)

        status_label.config(
            text=f"File decrypted:\n{output_file}",
            fg="blue"
        )

    except Exception as e:
        messagebox.showerror("Decryption Error", str(e))


# -------------------- GUI SETUP --------------------
root = tk.Tk()
root.title("🔐 File Encryption Tool")
root.geometry("520x360")
root.configure(bg="#e7f0fd")

# Header
header = tk.Label(
    root,
    text="🔐 File Encryption Tool",
    font=("Arial", 20, "bold"),
    bg="#e7f0fd"
)
header.pack(pady=15)

# File selector frame
frame = tk.Frame(root, bg="#e7f0fd")
frame.pack()

tk.Label(
    frame,
    text="Select File:",
    font=("Arial", 12),
    bg="#e7f0fd"
).grid(row=0, column=0, padx=5, pady=5)

entry_file = tk.Entry(frame, width=40, font=("Arial", 12))
entry_file.grid(row=0, column=1, padx=5)

tk.Button(
    frame, text="Browse", command=select_file
).grid(row=0, column=2, padx=5)

# Action buttons
tk.Button(
    root, text="Encrypt File", font=("Arial", 12, "bold"),
    width=18, bg="#d0f0c0", command=encrypt_file
).pack(pady=10)

tk.Button(
    root, text="Decrypt File", font=("Arial", 12, "bold"),
    width=18, bg="#f0d0d0", command=decrypt_file
).pack(pady=5)

# Status label
status_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#e7f0fd"
)
status_label.pack(pady=20)

root.mainloop()

