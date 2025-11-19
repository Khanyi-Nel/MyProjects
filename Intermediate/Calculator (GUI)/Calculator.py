import tkinter as tk
import math

# -----------------------------
# GLOBALS
# -----------------------------
current_theme = "dark"
memory_slots = {"M1": 0, "M2": 0}

# -----------------------------
# THEMES
# -----------------------------
themes = {
    "dark": {
        "bg_main": "#1e1e1e",
        "bg_dark": "#252526",
        "bg_btn": "#3c3c3c",
        "bg_btn_spec": "#007acc",
        "fg_text": "#ffffff",
        "fg_secondary": "#cccccc",
        "history_bg": "#333333",
    },
    "light": {
        "bg_main": "#f2f2f2",
        "bg_dark": "#ffffff",
        "bg_btn": "#e0e0e0",
        "bg_btn_spec": "#0096ff",
        "fg_text": "#000000",
        "fg_secondary": "#444444",
        "history_bg": "#dddddd",
    }
}

# -----------------------------
# GUI SETUP
# -----------------------------
window = tk.Tk()
window.title("Scientific Calculator")
window.state("zoomed")

# -----------------------------
# SET WINDOW ICON
# -----------------------------
# Try Windows .ico icon
try:
    window.iconbitmap("calculator.ico")  # Make sure calculator.ico is in the same folder
except Exception as e:
    print("Could not load .ico icon:", e)

# Cross-platform .png icon
try:
    icon_img = tk.PhotoImage(file="calculator.png")  # Make sure calculator.png is in the same folder
    window.iconphoto(True, icon_img)
except Exception as e:
    print("Could not load .png icon:", e)

# -----------------------------
# THEME FUNCTIONS
# -----------------------------
def apply_theme():
    theme = themes[current_theme]

    window.configure(bg=theme["bg_main"])
    display.configure(bg=theme["bg_dark"], fg=theme["fg_text"], insertbackground=theme["fg_text"])

    # Update all buttons
    for btn in all_buttons:
        if btn.cget("text") == "=":
            btn.configure(bg=theme["bg_btn_spec"], fg="white")
        elif btn.cget("text") == "C":
            btn.configure(bg="#cc0000", fg="white")
        else:
            btn.configure(bg=theme["bg_btn"], fg=theme["fg_text"])
    
    toggle_btn.configure(bg=theme["bg_btn"], fg=theme["fg_text"])
    
    # History panel
    history_frame.configure(bg=theme["history_bg"])
    history_title.configure(bg=theme["bg_btn"], fg=theme["fg_text"])
    history_list.configure(bg=theme["history_bg"], fg=theme["fg_text"])

def toggle_theme():
    global current_theme
    current_theme = "light" if current_theme == "dark" else "dark"
    apply_theme()

# -----------------------------
# CALCULATOR FUNCTIONS
# -----------------------------
def button_click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        expression = display.get()
        expression = expression.replace("^", "**")
        expression = expression.replace("√", "math.sqrt")

        result = str(eval(expression, {"__builtins__": None}, math.__dict__))
        
        display.delete(0, tk.END)
        display.insert(0, result)
        history_list.insert(tk.END, expression + " = " + result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

def toggle_history():
    if history_frame.winfo_ismapped():
        history_frame.pack_forget()
    else:
        history_frame.pack(side="right", fill="y")

def memory_save(slot):
    try:
        value = float(display.get())
        memory_slots[slot] = value
        history_list.insert(tk.END, f"Saved {value} to {slot}")
    except:
        pass

def memory_recall(slot):
    display.delete(0, tk.END)
    display.insert(0, str(memory_slots[slot]))

def memory_clear(slot):
    memory_slots[slot] = 0
    history_list.insert(tk.END, f"Cleared {slot}")

# -----------------------------
# DISPLAY
# -----------------------------
display = tk.Entry(window, font=("Arial", 28), borderwidth=5, relief="ridge", justify="right")
display.pack(pady=20, padx=10, fill="x")

# -----------------------------
# MAIN FRAME
# -----------------------------
main_frame = tk.Frame(window)
main_frame.pack(fill="both", expand=True)

# -----------------------------
# BUTTONS
# -----------------------------
buttons = [
    ["sin(", "cos(", "tan(", "log(", "sqrt(", "^", "(", ")"],
    ['7', '8', '9', '/', "MS1", "MR1", "MC1"],
    ['4', '5', '6', '*', "MS2", "MR2", "MC2"],
    ['1', '2', '3', '-'],
    ['0', '.', 'C', '+'],
]

memory_actions = {
    "MS1": lambda: memory_save("M1"),
    "MR1": lambda: memory_recall("M1"),
    "MC1": lambda: memory_clear("M1"),
    "MS2": lambda: memory_save("M2"),
    "MR2": lambda: memory_recall("M2"),
    "MC2": lambda: memory_clear("M2"),
}

all_buttons = []

for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "C":
            cmd = clear_display
        elif char in memory_actions:
            cmd = memory_actions[char]
        else:
            cmd = lambda ch=char: button_click(ch)

        btn = tk.Button(main_frame, text=char, font=("Arial", 18), command=cmd)
        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
        all_buttons.append(btn)

rows = len(buttons)
cols = max(len(row) for row in buttons)

for r in range(rows):
    main_frame.rowconfigure(r, weight=1)
for c in range(cols):
    main_frame.columnconfigure(c, weight=1)

equals_btn = tk.Button(window, text="=", font=("Arial", 26), command=calculate)
equals_btn.pack(fill="x", padx=10, pady=10)
all_buttons.append(equals_btn)

# -----------------------------
# HISTORY PANEL
# -----------------------------
history_frame = tk.Frame(window, width=300)
history_title = tk.Label(history_frame, text="History", font=("Arial", 18))
history_title.pack(fill="x")
history_list = tk.Listbox(history_frame, font=("Arial", 14))
history_list.pack(fill="both", expand=True)

# -----------------------------
# TOGGLE BUTTONS
# -----------------------------
toggle_btn = tk.Button(window, text="Toggle Theme (Light/Dark)", font=("Arial", 16), command=toggle_theme)
toggle_btn.pack(side="right", padx=10, pady=10)

toggle_history_btn = tk.Button(window, text="Toggle History", font=("Arial", 16), command=toggle_history)
toggle_history_btn.pack(side="left", padx=10, pady=10)

# -----------------------------
# APPLY INITIAL THEME
# -----------------------------
apply_theme()

# -----------------------------
# RUN GUI
# -----------------------------
window.mainloop()
