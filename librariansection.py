from tkinter import *
from addbooks import *
from issuebook import *
from returnbook import *
from viewbooks import *
from viewissuedbooks import *
def librariansectionpage():
    win=Tk()
    win.geometry("900x900")
    Label(win,text="Librarian Section",fg="dark blue",font=("Arial",25)).place(x=260,y=30)
    Button(win,text="Add Books",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=addbookspage).place(x=250,y=100)
    Button(win,text="View Books",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=report).place(x=250,y=200)
    Button(win,text="Issue Book",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=issuebookpage).place(x=250,y=300)
    Button(win,text="View Issued Books",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=issuedbooksreport).place(x=250,y=400)
    Button(win,text="Return Book",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=returnbookpage).place(x=250,y=500)

