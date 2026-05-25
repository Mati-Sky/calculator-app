import tkinter as tk

# ------------------ FUNCTIONS ------------------ #

def add_to_input(value):
    global expression
    expression += str(value)
    input_text.set(expression)

def calculate():
    global expression
    try:
        allowed_chars = "0123456789+-*/.%"
        if any(char not in allowed_chars for char in expression):
            raise ValueError

        expression = expression.replace('%', '/100')

        result = eval(expression)  # ← KEEP as number first

        # Fix: convert 3.0 → 3
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        result = str(result)  # ← convert AFTER fixing

        input_text.set(result)
        expression = result

    except ZeroDivisionError:
        input_text.set("Cannot divide by 0")
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

def clear_input():
    global expression
    expression = ""
    input_text.set("")

def backspace():
    global expression
    expression = expression[:-1]
    input_text.set(expression)




# ------------------ UI SETUP ------------------ #

window = tk.Tk()
window.title("Sky's Calculator")
window.geometry("350x400")
window.configure(bg="#0f172a")  # dark background

expression = ""
input_text = tk.StringVar()

# Display
display = tk.Label(
    window,
    textvariable=input_text,
    bg="#020617",
    fg="white",
    font=("Arial", 20),
    anchor="e",
    padx=10,
    pady=10
)
display.grid(row=0, column=0, columnspan=4, sticky="nsew")

# ------------------ COLORS ------------------ #

num_color = "#14b8a6"   # teal
op_color = "#334155"    # muted blue/gray
accent_color = "#22c55e"  # green (ONLY for =)

# ------------------ BUTTON STYLE ------------------ #

btn_style = {
    "font": ("Segoe UI", 14),
    "bd": 0.6,              
    "relief": "solid",    
    "fg": "white",
    "height": 2
}

num_color = "#14b8a6"     # teal
op_color = "#334155"      # muted blue-gray
accent_color = "#22c55e"  # green (=)
 
# Top row
tk.Button(window, text="C", bg=op_color, command=clear_input, **btn_style).grid(row=1, column=0, sticky="nsew")
tk.Button(window, text="⌫", bg=op_color, command=backspace, **btn_style).grid(row=1, column=1, sticky="nsew")
tk.Button(window, text="%", bg=op_color, command=lambda: add_to_input('%'), **btn_style).grid(row=1, column=2, sticky="nsew")
tk.Button(window, text="/", bg=op_color, command=lambda: add_to_input('/'), **btn_style).grid(row=1, column=3, sticky="nsew")

# Rows
buttons = [
    ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('*', 2, 3),
    ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('-', 3, 3),
    ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('+', 4, 3),
]

for (text, row, col) in buttons:
    color = num_color if text.isdigit() else op_color
    tk.Button(
        window,
        text=text,
        bg=color,
        command=lambda t=text: add_to_input(t),
        **btn_style
    ).grid(row=row, column=col, sticky="nsew")

# ------------------ BOTTOM ROW FIX ------------------ #

tk.Button(window, text="00", bg=num_color,
          command=lambda: add_to_input('00'), **btn_style)\
    .grid(row=5, column=0, sticky="nsew")

tk.Button(window, text="0", bg=num_color,
          command=lambda: add_to_input('0'), **btn_style)\
    .grid(row=5, column=1, sticky="nsew")

tk.Button(window, text=".", bg=num_color,
          command=lambda: add_to_input('.'), **btn_style)\
    .grid(row=5, column=2, sticky="nsew")


# BIG equals button (taller)
tk.Button(window, text="=", bg=accent_color,
          command=calculate, **btn_style)\
    .grid(row=5, column=3, sticky="nsew")

# ------------------ GRID CONFIG ------------------ #

for i in range(6):
    window.grid_rowconfigure(i, weight=1)

for i in range(4):
    window.grid_columnconfigure(i, weight=1)

# ------------------ RUN ------------------ #

if __name__ == "__main__":
    window.mainloop()