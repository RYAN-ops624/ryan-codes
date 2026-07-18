import tkinter as tk
from tkinter import messagebox

# Functions for calculator logic
def press_key(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

def clear_field():
    global expression
    expression = ""
    input_text.set("")

def calculate():
    global expression
    try:
        # Evaluate the string expression safely
        result = str(eval(expression))
        input_text.set(result)
        expression = result  # Keep result for further operations
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
        clear_field()
    except Exception:
        messagebox.showerror("Error", "Invalid Input")
        clear_field()

# Initialize main window
window = tk.Tk()
window.title("Calculator")
window.geometry("350x450")
window.resizable(0, 0)
window.configure(bg="#202020")

expression = ""
input_text = tk.StringVar()

# Display Screen Frame
input_frame = tk.Frame(window, width=350, height=70, bd=0, highlightbackground="#333", highlightcolor="#333", highlightthickness=1)
input_frame.pack(side=tk.TOP, fill=tk.BOTH)

# Display Screen Entry field
input_field = tk.Entry(input_frame, font=('Arial', 24, 'bold'), textvariable=input_text, width=50, bg="#2d2d2d", fg="#ffffff", bd=0, justify=tk.RIGHT)
input_field.grid(row=0, column=0, ipady=15) 

# Buttons Frame
buttons_frame = tk.Frame(window, width=350, height=380, bg="#202020")
buttons_frame.pack()

# Button layouts and styling
button_config = {
    "font": ('Arial', 14, 'bold'),
    "fg": "#ffffff",
    "bg": "#3b3b3b",
    "activebackground": "#505050",
    "activeforeground": "#ffffff",
    "bd": 0,
    "relief": "flat"
}

# Row 1: Clear and Division
clear_btn = tk.Button(buttons_frame, text="C", width=24, height=3, command=clear_field, **button_config)
clear_btn.grid(row=0, column=0, columnspan=3, padx=1, pady=1)
clear_btn.configure(bg="#d9534f", activebackground="#c9302c") # Accent color for Clear

divide_btn = tk.Button(buttons_frame, text="/", width=7, height=3, command=lambda: press_key("/"), **button_config)
divide_btn.grid(row=0, column=3, padx=1, pady=1)
divide_btn.configure(bg="#f0ad4e", fg="#000000", activebackground="#ec971f") # Accent color for operators

# Row 2: 7, 8, 9, Multiply
btn7 = tk.Button(buttons_frame, text="7", width=7, height=3, command=lambda: press_key(7), **button_config)
btn7.grid(row=1, column=0, padx=1, pady=1)
btn8 = tk.Button(buttons_frame, text="8", width=7, height=3, command=lambda: press_key(8), **button_config)
btn8.grid(row=1, column=1, padx=1, pady=1)
btn9 = tk.Button(buttons_frame, text="9", width=7, height=3, command=lambda: press_key(9), **button_config)
btn9.grid(row=1, column=2, padx=1, pady=1)
multiply_btn = tk.Button(buttons_frame, text="*", width=7, height=3, command=lambda: press_key("*"), **button_config)
multiply_btn.grid(row=1, column=3, padx=1, pady=1)
multiply_btn.configure(bg="#f0ad4e", fg="#000000", activebackground="#ec971f")

# Row 3: 4, 5, 6, Subtract
btn4 = tk.Button(buttons_frame, text="4", width=7, height=3, command=lambda: press_key(4), **button_config)
btn4.grid(row=2, column=0, padx=1, pady=1)
btn5 = tk.Button(buttons_frame, text="5", width=7, height=3, command=lambda: press_key(5), **button_config)
btn5.grid(row=2, column=1, padx=1, pady=1)
btn6 = tk.Button(buttons_frame, text="6", width=7, height=3, command=lambda: press_key(6), **button_config)
btn6.grid(row=2, column=2, padx=1, pady=1)
subtract_btn = tk.Button(buttons_frame, text="-", width=7, height=3, command=lambda: press_key("-"), **button_config)
subtract_btn.grid(row=2, column=3, padx=1, pady=1)
subtract_btn.configure(bg="#f0ad4e", fg="#000000", activebackground="#ec971f")

# Row 4: 1, 2, 3, Add
btn1 = tk.Button(buttons_frame, text="1", width=7, height=3, command=lambda: press_key(1), **button_config)
btn1.grid(row=3, column=0, padx=1, pady=1)
btn2 = tk.Button(buttons_frame, text="2", width=7, height=3, command=lambda: press_key(2), **button_config)
btn2.grid(row=3, column=1, padx=1, pady=1)
btn3 = tk.Button(buttons_frame, text="3", width=7, height=3, command=lambda: press_key(3), **button_config)
btn3.grid(row=3, column=2, padx=1, pady=1)
add_btn = tk.Button(buttons_frame, text="+", width=7, height=3, command=lambda: press_key("+"), **button_config)
add_btn.grid(row=3, column=3, padx=1, pady=1)
add_btn.configure(bg="#f0ad4e", fg="#000000", activebackground="#ec971f")

# Row 5: 0, Decimal, Equals
btn0 = tk.Button(buttons_frame, text="0", width=15, height=3, command=lambda: press_key(0), **button_config)
btn0.grid(row=4, column=0, columnspan=2, padx=1, pady=1)
decimal_btn = tk.Button(buttons_frame, text=".", width=7, height=3, command=lambda: press_key("."), **button_config)
decimal_btn.grid(row=4, column=2, padx=1, pady=1)
equals_btn = tk.Button(buttons_frame, text="=", width=7, height=3, command=calculate, **button_config)
equals_btn.grid(row=4, column=3, padx=1, pady=1)
equals_btn.configure(bg="#5cb85c", activebackground="#4cae4c") # Accent color for Equals

window.mainloop()