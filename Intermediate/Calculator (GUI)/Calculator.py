import tkinter as tk

# --- Functions ---
def button_click(value):
    """Append clicked button's value to the display."""
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    """Clear the display field."""
    display.delete(0, tk.END)

def calculate():
    """Evaluate the expression in the display."""
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# --- GUI Setup ---
window = tk.Tk()
window.title("Calculator")
window.geometry("320x400")

# Display field
display = tk.Entry(window, font=("Arial", 24), borderwidth=2, relief="ridge", justify="right")
display.pack(pady=20, padx=10, fill="x")

# Buttons layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', 'C', '+']
]

# Button frame
frame = tk.Frame(window)
frame.pack()

# Create buttons
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == 'C':
            btn = tk.Button(frame, text=char, width=5, height=2, font=("Arial", 18), command=clear_display)
        else:
            btn = tk.Button(frame, text=char, width=5, height=2, font=("Arial", 18),
                            command=lambda ch=char: button_click(ch))
        btn.grid(row=r, column=c, padx=5, pady=5)

# Equals button
equals_btn = tk.Button(window, text="=", font=("Arial", 20), bg="lightblue",
                       command=calculate)
equals_btn.pack(fill="x", padx=10, pady=10)

# Run the GUI
window.mainloop()

