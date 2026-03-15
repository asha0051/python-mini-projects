import tkinter as tk
from calculator_engine import calculate_expression, set_mode

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("500x750")
root.configure(bg="#1e1e1e")

for i in range(5):
    root.grid_columnconfigure(i, weight=1)
for i in range(10):
    root.grid_rowconfigure(i, weight=1)

# ===== ช่องแสดงผล =====
entry = tk.Entry(
    root,
    font=("Arial", 22),
    bg="#1e1e1e",
    fg="white",
    bd=0,
    insertbackground="white",
    justify="right"
)
entry.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=10, pady=10)

# ===== History =====
history_box = tk.Text(
    root,
    height=4,
    bg="#2a2a2a",
    fg="lightgreen",
    font=("Consolas", 10)
)
history_box.grid(row=1, column=0, columnspan=5, sticky="nsew", padx=10)
history_box.config(state="disabled")

mode = "DEG"

def toggle_mode():
    global mode
    if mode == "DEG":
        mode = "RAD"
    else:
        mode = "DEG"

    set_mode(mode)
    mode_btn.config(text=mode)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def delete():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

def calculate():
    expression = entry.get()
    result = calculate_expression(expression)

    history_box.config(state="normal")
    history_box.insert(tk.END, f"{expression} = {result}\n")
    history_box.config(state="disabled")

    entry.delete(0, tk.END)
    entry.insert(0, result)

buttons = [
    ('sin(',2,0), ('cos(',2,1), ('tan(',2,2), ('log(',2,3), ('√',2,4),
    ('π',3,0), ('e',3,1), ('(',3,2), (')',3,3), ('^',3,4),

    ('7',4,0), ('8',4,1), ('9',4,2), ('/',4,3), ('C',4,4),
    ('4',5,0), ('5',5,1), ('6',5,2), ('*',5,3), ('DEL',5,4),
    ('1',6,0), ('2',6,1), ('3',6,2), ('-',6,3), ('%',6,4),
    ('0',7,0), ('.',7,1), ('=',7,2), ('+',7,3),
]

for (text, row, col) in buttons:

    if text == "=":
        cmd = calculate
        color = "#ff9500"
    elif text == "C":
        cmd = clear
        color = "#d9534f"
    elif text == "DEL":
        cmd = delete
        color = "#e0a64b"
    elif text == "√":
        cmd = lambda: click("sqrt(")
        color = "#3a3a3a"
    elif text == "π":
        cmd = lambda: click("pi")
        color = "#3a3a3a"
    elif text == "e":
        cmd = lambda: click("e")
        color = "#3a3a3a"
    elif text == "^":
        cmd = lambda: click("^")
        color = "#3a3a3a"
    else:
        cmd = lambda t=text: click(t)
        color = "#3a3a3a"

    tk.Button(
        root,
        text=text,
        font=("Arial", 16),
        bg=color,
        fg="white",
        command=cmd
    ).grid(row=row, column=col, padx=2, pady=2, sticky="nsew")

# ปุ่มสลับโหมด
mode_btn = tk.Button(
    root,
    text="DEG",
    font=("Arial", 14),
    bg="#444",
    fg="white",
    command=toggle_mode
)
mode_btn.grid(row=8, column=0, columnspan=5, sticky="nsew", padx=10, pady=5)

root.mainloop()