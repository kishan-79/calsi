import tkinter as tk


def click(x):
    entry.insert(tk.END, x)

def clear():
    entry.delete(0, tk.END)


def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
def backspace():
      entry.delete(0, tk.END)
      entry.insert(0, entry.get()[:-1])


root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")
root.resizable(False, False)


entry = tk.Entry(
    root,
    font=("Arial", 20),
    bg="white",
    fg="blue",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '+',
    '1', '2', '3', '-',
    '0', '=', '.', '*'
]

r = 1
c = 0

for b in buttons:
    if b == "=":
        cmd = calc
        bg = "red"
    else:
        cmd = lambda x=b: click(x)
        bg = "black" if b in "+-*/" else "black"

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Arial", 16),
        bg=bg,
        fg="white",
        bd=0,
        width=6,
        height=2
    ).grid(row=r, column=c, padx=4, pady=4)
    tk.Button(
        root,
        text="back",
        command=backspace,
        font=("Arial", 16),
        bg="orange",
        fg="white",
        bd=0,
        width=4,
        height=1
    ).grid(row=r+1, column=0, padx=4, pady=4)
    
       

    c += 1
    if c == 4:
        c = 0
        r += 1


tk.Button(
    root,
    text="C",
    command=clear,
    bg="green",
    fg="white",
    bd=0,
    width=22,
    height=2
).grid(row=r, column=0, columnspan=4, padx=4, pady=4)

root.mainloop()
