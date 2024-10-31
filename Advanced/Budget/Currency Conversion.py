import tkinter as tk
from tkinter import ttk
import requests
from tkinter import messagebox

# Supported currencies
supported_currencies = ["USD", "EUR", "GBP", "ZAR", "JPY", "CAD"]

# Currency Conversion Function
def convert_currency():
    from_currency = from_currency_dropdown.get()
    to_currency = to_currency_dropdown.get()
    amount = entry_amount.get()

    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        
        # Fetch the exchange rate data
        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        response = requests.get(url)
        
        # Check for successful response
        if response.status_code != 200:
            raise Exception("Error fetching data from currency converter API.")
        
        rates = response.json().get("rates")
        
        # Check if the target currency is in the response
        if to_currency not in rates:
            raise ValueError(f"Conversion rate for {to_currency} not available.")
        
        # Perform conversion
        converted_amount = amount * rates[to_currency]
        
        # Display result
        output_label.config(text=f"Converted Amount: {to_currency} {converted_amount:.2f}")

    except ValueError as e:
        messagebox.showerror("Invalid input", str(e))
    except Exception as e:
        messagebox.showerror("Conversion error", f"Could not convert. {str(e)}")

# GUI setup
app = tk.Tk()
app.title("Currency Converter")

# Labels and dropdowns for "From" and "To" currencies
tk.Label(app, text="From Currency:").grid(row=0, column=0, padx=10, pady=5)
from_currency_var = tk.StringVar()
from_currency_dropdown = ttk.Combobox(app, textvariable=from_currency_var, values=supported_currencies, state="readonly")
from_currency_dropdown.grid(row=0, column=1, padx=10, pady=5)
from_currency_dropdown.current(0)  # Default to first currency

tk.Label(app, text="To Currency:").grid(row=1, column=0, padx=10, pady=5)
to_currency_var = tk.StringVar()
to_currency_dropdown = ttk.Combobox(app, textvariable=to_currency_var, values=supported_currencies, state="readonly")
to_currency_dropdown.grid(row=1, column=1, padx=10, pady=5)
to_currency_dropdown.current(3)  # Default to third currency

# Amount entry
tk.Label(app, text="Amount:").grid(row=2, column=0, padx=10, pady=5)
entry_amount = tk.Entry(app)
entry_amount.grid(row=2, column=1, padx=10, pady=5)

# Convert button
convert_button = tk.Button(app, text="Convert", command=convert_currency)
convert_button.grid(row=3, column=0, columnspan=2, pady=10)

# Output label
output_label = tk.Label(app, text="Converted Amount: ")
output_label.grid(row=4, column=0, columnspan=2, pady=10)

# Start the GUI event loop
app.mainloop()
