import tkinter as tk
from tkinter import messagebox

# ----- Static Example Exchange Rates (Relative to USD) -----
exchange_rates = {
    "USD": 1.00,
    "ZAR": 18.40,
    "GBP": 0.80,
    "JPY": 146.50
}

def convert_currency():
    from_code = entry_from.get().upper()
    to_code = entry_to.get().upper()
    amount_text = entry_amount.get()

    # Validate currency codes
    if from_code not in exchange_rates or to_code not in exchange_rates:
        messagebox.showerror("Invalid Currency", "Please enter valid currency codes (USD, ZAR, GBP, JPY)")
        return

    # Validate amount
    try:
        amount = float(amount_text)
    except ValueError:
        messagebox.showerror("Invalid Amount", "Please enter a valid number.")
        return

    # Convert
    amount_in_usd = amount / exchange_rates[from_code]
    converted = amount_in_usd * exchange_rates[to_code]

    output_label.config(text=f"{amount:.2f} {from_code} = {converted:.2f} {to_code}")

# ---------------- GUI --------------------
root = tk.Tk()
root.title("Currency Converter")
root.geometry("350x300")
root.configure(bg="#e8f6ff")

title = tk.Label(root, text="Currency Converter", font=("Arial", 18, "bold"), bg="#e8f6ff")
title.pack(pady=10)

tk.Label(root, text="Amount:", bg="#e8f6ff").pack()
entry_amount = tk.Entry(root, font=("Arial", 12))
entry_amount.pack()

tk.Label(root, text="From Currency Code (USD/ZAR/GBP/JPY):", bg="#e8f6ff").pack()
entry_from = tk.Entry(root, font=("Arial", 12))
entry_from.pack()

tk.Label(root, text="To Currency Code:", bg="#e8f6ff").pack()
entry_to = tk.Entry(root, font=("Arial", 12))
entry_to.pack()

convert_button = tk.Button(root, text="Convert", font=("Arial", 12, "bold"), command=convert_currency)
convert_button.pack(pady=10)

output_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#e8f6ff")
output_label.pack(pady=10)

root.mainloop()

