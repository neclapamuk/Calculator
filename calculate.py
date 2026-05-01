import tkinter as tk

root = tk.Tk()
root.title("My Calculator")

entry = tk.Entry(root, width=100, justify="right")
entry.grid(row=0, column=0, columnspan=4)

def click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def equal():
    try:
            result = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(0, result)
    except:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")


def click(value):
    current = entry.get()

    if current == "Error":
        entry.delete(0, tk.END)
        entry.insert(0, str(value))
    else:
        entry.insert(tk.END, str(value))

btn1= tk.Button(root, text="1", width=5, height=2,command=lambda:click(1))
btn1.grid(row=2, column=0)
btn2= tk.Button(root, text="2", width=5, height=2,command=lambda:click(2))
btn2.grid(row=3, column=0)
btn3= tk.Button(root, text="3", width=5, height=2,command=lambda:click(3))
btn3.grid(row=4, column=0)
btn4= tk.Button(root, text="4", width=5, height=2,command=lambda:click(4))
btn4.grid(row=5, column=0)
btn5= tk.Button(root, text="5", width=5, height=2,command=lambda:click(5))
btn5.grid(row=6, column=0)
btn6= tk.Button(root, text="6", width=5, height=2,command=lambda:click(6))
btn6.grid(row=7, column=0)
btn7= tk.Button(root, text="7", width=5, height=2,command=lambda:click(7))
btn7.grid(row=8, column=0)
btn8= tk.Button(root, text="8", width=5, height=2,command=lambda:click(8))
btn8.grid(row=9, column=0)
btn9= tk.Button(root, text="9", width=5, height=2,command=lambda:click(9))
btn9.grid(row=10, column=0)
btn0= tk.Button(root, text="0", width=5, height=2,command=lambda:click(0))
btn0.grid(row=1, column=0)


btn_add=tk.Button(root, text="+", width=5, height=2 ,command=lambda: click("+"))
btn_add.grid(row=1, column=3)

btn_equal=tk.Button(root, text="=", width=5, height=2 ,command=equal)
btn_equal.grid(row=2, column=3)

btn_clear = tk.Button(root, text="Clear", width=5, height=2 ,command=lambda: entry.delete(0, tk.END))
btn_clear.grid(row=4, column=1)

btn_extraction=tk.Button(root, text="-", width=5, height=2,command=lambda: click("-"))
btn_extraction.grid(row=3, column=3)

btn_div=tk.Button(root, text="/", width=5, height=2,command=lambda: click("/"))
btn_div.grid(row=4, column=3)

btn_mul = tk.Button(root, text="*", width=5, height=2,command=lambda: click("*"))
btn_mul.grid(row=6, column=3)

btn_dot=tk.Button(root, text=".", width=5, height=2,command=lambda: click("."))
btn_dot.grid(row=5, column=3)

def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current[:-1])

btn_backspace=tk.Button(root, text="<-", width=5, height=2,command=backspace)
btn_backspace.grid(row=7, column=3)

def key_handler(event):
    key = event.char

    if key in "0123456789+-*/.":
        click(key)

    elif key == "=":
        equal()

    elif event.keysym == "Return":
        equal()

    elif event.keysym == "Backspace":
        backspace()

root.bind("<Key>", key_handler)



root.mainloop()