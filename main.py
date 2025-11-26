from tkinter import *

executable = ""

root = Tk()

def button_click(number):
    global executable
    textbox.config(state="normal")
    if number == "+" or number == "-":
        if executable[len(executable) - 1] != "-" or executable[len(executable) - 1] != "+":
            textbox.insert(END, number)
            executable = executable + number
    else:
        executable = executable + number
        textbox.insert(END, number)
    textbox.config(state="disabled")

def button_equal():
    global executable
    textbox.config(state="normal")
    textbox.delete("1.0", END)
    textbox.insert(END, str(eval(executable)))
    executable = str(eval(executable))
    textbox.config(state="disabled")

def button_multiply(symbol):
    global executable
    textbox.config(state="normal")
    if executable[len(executable) - 1] != "*":
        textbox.insert(END, symbol)
        executable = executable + "*"
    textbox.config(state="disabled")

def button_divide(symbol):
    global executable
    textbox.config(state="normal")
    if executable[len(executable) - 1] != "/":
        textbox.insert(END, symbol)
        executable = executable + "/"
    textbox.config(state="disabled")

def clear():
    global executable
    textbox.config(state="normal")
    executable = ""
    textbox.delete("1.0", END)
    textbox.config(state="disabled")

root.title("Calculator")
root.iconphoto(True,PhotoImage(file="img.png"))

textbox = Text(root, width=40, height=1)
textbox.place(x=2, y=10)
textbox.config(state="disabled")
btn1 = Button(root, text="1",width=9,height=3, command=lambda: button_click("1"))
btn2 = Button(root, text="2",width=9,height=3, command=lambda: button_click("2"))
btn3 = Button(root, text="3",width=9,height=3, command=lambda: button_click("3"))
btn4 = Button(root, text="4",width=9,height=3, command=lambda: button_click("4"))
btn5 = Button(root, text="5",width=9,height=3, command=lambda: button_click("5"))
btn6 = Button(root, text="6",width=9,height=3, command=lambda: button_click("6"))
btn7 = Button(root, text="7",width=9,height=3, command=lambda: button_click("7"))
btn8 = Button(root, text="8",width=9,height=3, command=lambda: button_click("8"))
btn9 = Button(root, text="9",width=9,height=3, command=lambda: button_click("9"))
btn0 = Button(root, text="0",width=9,height=3, command=lambda: button_click("0"))
btn_clear = Button(root, text="C",width=9,height=3, command=clear)
btn_eq = Button(root, text="=",width=9,height=3, command=button_equal)
btn_plus = Button(root, text="+",width=9,height=3, command=lambda: button_click("+"))
btn_minus = Button(root, text="-",width=9,height=3, command=lambda: button_click("-"))
btn_add = Button(root, text="×",width=9,height=3, command=lambda: button_multiply("×"))
btn_divide = Button(root, text="÷",width=9,height=3, command=lambda: button_divide("÷"))

btn1.place(x=10, y=40)
btn2.place(x=90, y=40)
btn3.place(x=170, y=40)
btn4.place(x=10, y=100)
btn5.place(x=90, y=100)
btn6.place(x=170, y=100)
btn7.place(x=10, y=160)
btn8.place(x=90, y=160)
btn9.place(x=170, y=160)
btn0.place(x=90, y=220)
btn_clear.place(x=10, y=220)
btn_eq.place(x=170, y=220)
btn_plus.place(x=250, y=40)
btn_minus.place(x=250, y=100)
btn_add.place(x=250, y=160)
btn_divide.place(x=250, y=220)

root.geometry("330x300")



root.mainloop()

