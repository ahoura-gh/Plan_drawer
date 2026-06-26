import tkinter
import turtle
import sys

def exeption(message):
    exe = tkinter.Tk()
    exe.title("Error")
    exe.geometry("300x50+500+170")
    exe.resizable(False,False)
    exe.attributes("-top",True)
    lbl = tkinter.Label(exe,text=message,padx=20,pady=20)
    lbl.pack()
    top.after(3000,exe.destroy)

def forward():
    turtle.title("Plan")
    global entry
    try:
        string = entry.get()
        turtle.down()
        turtle.forward(float(string))
        turtle.up()
    except ValueError:
        exeption("Please enter a valid input.")
    finally:
        entry.delete(0,tkinter.END)

def backward():
    turtle.title("Plan")
    global entry
    try:
        string = entry.get()
        turtle.down()
        turtle.backward(float(string))
        turtle.up()
    except ValueError:
        exeption("Please enter a valid input.")
    finally:
        entry.delete(0, tkinter.END)

def left():
    turtle.title("Plan")
    global entry
    try:
        string = entry.get()
        turtle.down()
        turtle.lt(float(string))
        turtle.up()
    except ValueError:
        exeption("Please enter a valid input.")
    finally:
        entry.delete(0, tkinter.END)

def right():
    turtle.title("Plan")
    global entry
    try:
        string = entry.get()
        turtle.down()
        turtle.rt(float(string))
        turtle.up()
    except ValueError:
        exeption("Please enter a valid input.")
    finally:
        entry.delete(0, tkinter.END)

def coordinates():
    turtle.title("Plan")
    global entry
    try:
        string = entry.get()
        s = string.split(",")
        if len(s)!=2:
            raise ValueError ("Please enter two coordinates separated by a comma.")
        turtle.up()
        turtle.goto(float(s[0]), float(s[1]))
        turtle.down()
    except ValueError as e:
        exeption(str(e))
    finally:
        entry.delete(0, tkinter.END)

def write():
    turtle.title("Plan")
    global entry
    string = entry.get()
    if string:
        turtle.down()
        turtle.write(string)
        turtle.up()
    else:
        exeption("Please enter some text to write.")
    entry.delete(0, tkinter.END)

def clear():
    turtle.title("Plan")
    turtle.clear()

top = tkinter.Tk()

top.title("Control")
top.geometry("135x330+200+200")
top.resizable(False,False)
top.attributes("-top",True)
# top.config(bg="cyan")

entry = tkinter.Entry(top,width=18,bg="white")
entry.focus_set()
entry.pack()

btn_forward = tkinter.Button(text="Forward",font=20,bg="white",bd=5,relief="sunken",command=forward)
btn_forward.pack()

btn_backward = tkinter.Button(text="Backward",font=20,bg="white",bd=5,relief="sunken",command=backward)
btn_backward.pack()

btn_right = tkinter.Button(text="Right",font=20,bg="white",bd=5,relief="sunken",command=right)
btn_right.pack()

btn_left = tkinter.Button(text="Left",font=20,bg="white",bd=5,relief="sunken",command=left)
btn_left.pack()

btn_coordinates = tkinter.Button(text="Coordinates",font=20,bg="white",bd=5,relief="sunken",command=coordinates)
btn_coordinates.pack()

btn_write = tkinter.Button(text="Write",font=20,bg="white",bd=5,relief="sunken",command=write)
btn_write.pack()

btn_clear = tkinter.Button(text="Clear all",font=20,bg="white",bd=5,relief="sunken",command=clear)
btn_clear.pack()

btn_exit = tkinter.Button(text="Exit",font=20,bg="white",bd=5,relief="sunken",command=sys.exit)
btn_exit.pack()

tkinter.mainloop()