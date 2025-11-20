import os
import tkinter as tk
from tkinter import ttk
import math

# -----------------------------
# GLOBALS
# -----------------------------
current_theme = "light"
calculator_mode = "scientific"
memory_slots = {"M1": 0, "M2": 0}
all_buttons = []

# -----------------------------
# THEMES
# -----------------------------
themes = {
    "light": {
        "bg_main": "#d6f0ff",  # baby blue
        "bg_dark": "#e8dfff",  # light purple
        "bg_btn": "#ffffff",
        "bg_btn_spec": "#b3d9ff",
        "fg_text": "#000000",
        "fg_secondary": "#555555",
        "history_bg": "#e0e0e0",
    },
    "dark": {
        "bg_main": "#2b2b2b",
        "bg_dark": "#1a1a1a",
        "bg_btn": "#333333",
        "bg_btn_spec": "#444444",
        "fg_text": "#ffffff",
        "fg_secondary": "#cccccc",
        "history_bg": "#3c3c3c",
    }
}

# -----------------------------
# GUI SETUP
# -----------------------------
window = tk.Tk()
window.title("Modern Scientific Calculator")
window.geometry("520x650")
window.resizable(True, True)
 
base_path = os.path.dirname(os.path.abspath(__file__))
icon_path = os.path.join(base_path, "calculator.ico")
window.iconbitmap(icon_path)                         
# -----------------------------
# DISPLAY
# -----------------------------
display = tk.Entry(window, font=("Segoe UI", 22), borderwidth=3, relief="sunken", justify="right")
display.pack(padx=10, pady=15, fill="x")

# -----------------------------
# MAIN FRAME
# -----------------------------
main_frame = tk.Frame(window)
main_frame.pack(fill="both", expand=True, padx=10, pady=5)

# -----------------------------
# MEMORY ACTIONS
# -----------------------------
def memory_save(slot):
    try:
        memory_slots[slot] = float(display.get())
        history_list.insert(tk.END, f"Saved {memory_slots[slot]} to {slot}")
    except:
        pass

def memory_recall(slot):
    display.delete(0, tk.END)
    display.insert(0, str(memory_slots[slot]))

def memory_clear(slot):
    memory_slots[slot] = 0
    history_list.insert(tk.END, f"Cleared {slot}")

memory_actions = {
    "MS1": lambda: memory_save("M1"),
    "MR1": lambda: memory_recall("M1"),
    "MC1": lambda: memory_clear("M1"),
    "MS2": lambda: memory_save("M2"),
    "MR2": lambda: memory_recall("M2"),
    "MC2": lambda: memory_clear("M2"),
}

# -----------------------------
# BUTTON LAYOUTS
# -----------------------------
scientific_buttons = [
    ['sin(', 'cos(', 'tan(', 'arcsin(', 'arccos(', 'arctan('],
    ['sinh(', 'cosh(', 'tanh(', 'log(', 'ln(', '^', '√('],
    ['x²', 'x³', 'y^x', '√y('],
]

normal_buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', 'C', '+'],
    ['MS1', 'MR1', 'MC1', 'MS2', 'MR2', 'MC2'],
    ['π', 'e']
]

# -----------------------------
# THEME AND STYLE
# -----------------------------
style = ttk.Style()
style.theme_use('clam')
style.configure("Rounded.TButton",
                padding=8,
                relief="flat",
                borderwidth=0,
                font=("Segoe UI", 14),
                foreground="#000",
                background="#fff")
style.map("Rounded.TButton",
          background=[("active", "#b3d9ff")])

def apply_theme():
    theme = themes[current_theme]
    window.configure(bg=theme["bg_main"])
    display.configure(bg=theme["bg_dark"], fg=theme["fg_text"], insertbackground=theme["fg_text"])

# -----------------------------
# CALCULATOR FUNCTIONS
# -----------------------------
def button_click(value):
    if value == 'π':
        value = str(math.pi)
    elif value == 'e':
        value = str(math.e)
    elif value == 'x²':
        value = '**2'
    elif value == 'x³':
        value = '**3'
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        expr = display.get()
        expr = expr.replace("^", "**").replace("√(", "math.sqrt(")
        expr = expr.replace("√y(", "**(1/")  # for general roots
        # map inverse trig
        expr = expr.replace("arcsin(", "math.asin(")
        expr = expr.replace("arccos(", "math.acos(")
        expr = expr.replace("arctan(", "math.atan(")
        expr = expr.replace("ln(", "math.log(")  # natural log
        # hyperbolic
        expr = expr.replace("sinh(", "math.sinh(")
        expr = expr.replace("cosh(", "math.cosh(")
        expr = expr.replace("tanh(", "math.tanh(")
        result = str(eval(expr, {"__builtins__": None}, math.__dict__))
        display.delete(0, tk.END)
        display.insert(0, result)
        history_list.insert(tk.END, expr + " = " + result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# -----------------------------
# HISTORY PANEL
# -----------------------------
history_frame = tk.Frame(window, width=220)
history_title = tk.Label(history_frame, text="History", font=("Segoe UI", 14))
history_title.pack(fill="x")
history_list = tk.Listbox(history_frame, font=("Segoe UI", 12))
history_list.pack(fill="both", expand=True)

def toggle_history():
    if history_frame.winfo_ismapped():
        history_frame.pack_forget()
    else:
        history_frame.pack(side="right", fill="y")

# -----------------------------
# BUTTON CREATION
# -----------------------------
def update_buttons():
    for widget in main_frame.winfo_children():
        widget.destroy()
    all_buttons.clear()
    
    btn_layout = scientific_buttons + normal_buttons if calculator_mode == "scientific" else normal_buttons

    for r, row in enumerate(btn_layout):
        for c, char in enumerate(row):
            if char == "C":
                cmd = clear_display
            elif char in memory_actions:
                cmd = memory_actions[char]
            else:
                cmd = lambda ch=char: button_click(ch)

            btn = ttk.Button(main_frame, text=char, style="Rounded.TButton", command=cmd)
            btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4)
            all_buttons.append(btn)

    # Equals button
    equals_btn = ttk.Button(main_frame, text="=", style="Rounded.TButton", command=calculate)
    equals_btn.grid(row=len(btn_layout), column=0, columnspan=4, sticky="nsew", padx=4, pady=4)
    all_buttons.append(equals_btn)

    rows = len(btn_layout) + 1
    cols = max(len(row) for row in btn_layout)
    for r in range(rows):
        main_frame.rowconfigure(r, weight=1)
    for c in range(cols):
        main_frame.columnconfigure(c, weight=1)

# -----------------------------
# TOGGLE CONTROLS
# -----------------------------
controls_frame = tk.Frame(window, bg=themes[current_theme]["bg_main"])
controls_frame.pack(fill="x", padx=10, pady=5)

theme_btn = ttk.Button(controls_frame, text="Toggle Theme", command=lambda: [toggle_theme(), apply_theme()])
theme_btn.pack(side="left", padx=5)
mode_btn = ttk.Button(controls_frame, text="Toggle Mode", command=lambda: [switch_mode(), update_buttons()])
mode_btn.pack(side="left", padx=5)
history_btn = ttk.Button(controls_frame, text="Toggle History", command=toggle_history)
history_btn.pack(side="left", padx=5)

def toggle_theme():
    global current_theme
    current_theme = "dark" if current_theme == "light" else "light"

def switch_mode():
    global calculator_mode
    calculator_mode = "normal" if calculator_mode == "scientific" else "scientific"

# -----------------------------
# INITIALIZE
# -----------------------------
update_buttons()
apply_theme()

# -----------------------------
# RUN GUI
# -----------------------------
window.mainloop()
