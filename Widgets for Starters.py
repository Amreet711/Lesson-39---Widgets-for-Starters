from tkinter import *
from datetime import date

root = Tk()
root.title("Hello!")
root.geometry('400x300')

lbl = Label(text="Hi There!", fg="white", bg="lightblue", height=1, width=300)
lbl.pack()

name_lbl = Label(text="Full Name", fg="white", bg="lightblue")
name_entry = Entry()

def display():
    name = name_entry.get()
    message = "Welcome to the aplication \nToday's date is:"
    greet = "Hello " + name + "\n"

    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=3)

begin = Button(text="Begin", fg="white", bg="lightblue", height=1, command=display)

name_lbl.pack()
name_entry.pack()
text_box.pack()
begin.pack()
root.mainloop()