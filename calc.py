from tkinter import *

expr = ""

def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def equal():
    global expr
    try:
        result = eval(expr)
        display.set(str(result))
        expr = str(result)
    except:
        display.set("Error")
        expr = ""

def clear():
    global expr
    expr = ""
    display.set("")

def square():
    global expr
    try:
        result = eval(expr) ** 2
        expr = str(result)
        display.set(expr)
    except:
        display.set("Error")
        expr = ""

def cube():
    global expr
    try:
        result = eval(expr) ** 3
        expr = str(result)
        display.set(expr)
    except:
        display.set("Error")
        expr = ""

def sqrt():
    global expr
    try:
        result = eval(expr) ** 0.5
        expr = str(result)
        display.set(expr)
    except:
        display.set("Error")
        expr = ""

def reciprocal():
    global expr
    try:
        result = 1 / eval(expr)
        expr = str(result)
        display.set(expr)
    except:
        display.set("Error")
        expr = ""

def percentage():
    global expr
    try:
        result = eval(expr) / 100
        expr = str(result)
        display.set(expr)
    except:
        display.set("Error")
        expr = ""

def power():
    press("**")

def mod():
    press("%")

def backspace():
    global expr
    expr = expr[:-1]
    display.set(expr)


if __name__ == "__main__":

    root = Tk()
    root.title("Scientific Calculator")
    root.geometry("400x430")
    root.configure(bg="light green")

    display = StringVar()

    entry = Entry(
        root,
        textvariable=display,
        font=("Arial", 20),
        justify="right",
        bd=6
    )
    entry.grid(
        row=0, column=0,
        columnspan=4,
        padx=10, pady=10,
        ipadx=35, ipady=40
    )

    buttons = [
        ("9", 1, 0), ("8", 1, 1), ("7", 1, 2), ("/", 1, 3),
        ("6", 2, 0), ("5", 2, 1), ("4", 2, 2), ("*", 2, 3),
        ("3", 3, 0), ("2", 3, 1), ("1", 3, 2), ("-", 3, 3),
        ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
    ]

    for text, row, col in buttons:
        if text == "=":
            command = equal
        else:
            command = lambda x=text: press(x)

        Button(
            root, text=text,
            width=6, height=1,
            font=("Arial", 12, "bold"),
            bg="pink", fg="black",
            command=command
        ).grid(row=row, column=col, padx=3, pady=3)

    # Scientific functions
    functions = [
        ("x²", square),
        ("x³", cube),
        ("√", sqrt),
        ("1/x", reciprocal),
        ("%", percentage),
        ("xʸ", power),
        ("mod", mod),
        ("(", lambda: press("(")),
        (")", lambda: press(")")),
        ("DEL", backspace),
        ("Clear", clear),
    ]

    row = 5
    col = 0

    for text, command in functions:
        Button(
            root, text=text,
            width=7, height=1,
            font=("Arial", 10, "bold"),
            bg="yellow", fg="black",
            command=command
        ).grid(row=row, column=col, padx=3, pady=3)

        col += 1
        if col == 4:
            col = 0
            row += 1

    root.mainloop()



