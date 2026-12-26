from tkinter import *
from addlibrarian import *
from deletelibrarian import *
from viewlibrarian import*
from studentsection import *
def adminsectionpage():
    win=Tk()
    win.geometry("900x900")
    Label(win,text="Admin Section",fg="dark blue",font=("Arial",25)).place(x=270,y=30)
    Button(win,text="Add Librarian",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=addlibrarianpage).place(x=250,y=100)
    Button(win,text="View Librarian",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=viewlibrarianreport).place(x=250,y=200)
    Button(win,text="Delete Librarian",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=deletelibrarianpage).place(x=250,y=300)
    Button(win,text="Student Section",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=studentsectionpage).place(x=250,y=400)

