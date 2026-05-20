import tkinter as tk
import math

root = tk.Tk()
root.title("Smart Calculator")
root.geometry("350x500")

# ---------------------- ENTRY FIELD ------------------------
entry = tk.Entry(root, font=("Arial", 24), borderwidth=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20)

# ---------------------- HISTORY LIST ------------------------
history = []
dark = False  # For theme switch


# ---------------------- FUNCTIONS --------------------------
def button_click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def percentage():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, value / 100)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def calculate():
    try:
        result = eval(entry.get())
        history.append(entry.get() + " = " + str(result))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def show_history():
    print("\n--- CALCULATION HISTORY ---")
    for h in history:
        print(h)

def toggle_theme():
    global dark
    dark = not dark

    bg = "black" if dark else "white"
    fg = "white" if dark else "black"

    root.config(bg=bg)
    entry.config(bg=bg, fg=fg)

    for btn in buttons:
        btn.config(bg=bg, fg=fg, activebackground="#444" if dark else "#ddd")


# ---------------------- BUTTONS ----------------------------
buttons = []

button_texts = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=", "√"],
]

for r, row in enumerate(button_texts, 1):
    for c, char in enumerate(row):
        if char == "C":
            cmd = clear
        elif char == "⌫":
            cmd = backspace
        elif char == "%":
            cmd = percentage
        elif char == "=":
            cmd = calculate
        elif char == "√":
            cmd = lambda: button_click("**0.5")
        else:
            cmd = lambda val=char: button_click(val)

        btn = tk.Button(root, text=char, font=("Arial", 20), width=5, height=2, command=cmd)
        btn.grid(row=r, column=c, padx=5, pady=5)
        buttons.append(btn)

# ---------------------- EXTRA BUTTONS -----------------------
theme_btn = tk.Button(root, text="🌙", font=("Arial", 16), command=toggle_theme)
theme_btn.grid(row=6, column=0, pady=10)

history_btn = tk.Button(root, text="📜", font=("Arial", 16), command=show_history)
history_btn.grid(row=6, column=1, pady=10)


root.mainloop()
