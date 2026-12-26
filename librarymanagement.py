from tkinter import *
from adminlogin import *
from librarianlogin import *
def librarianmanagementpage():
    win=Tk()
    win.geometry("900x900")
    Label(win,text="Library Management",fg="dark blue",font=("Arial",25)).place(x=270,y=100)
    Button(win,text="Admin Login",bg="#E3F2FD",fg="red",width=15,font=("Arial",22),command=adminloginformpage).place(x=270,y=200)
    Button(win,text="Librarian Login",bg="#E3F2FD",fg="red",width=15,font=("Arial",22),command=librarianloginformpage).place(x=270,y=300)
librarianmanagementpage()   
