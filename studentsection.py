from tkinter import *
from addstudent import *
from viewstudent import *
from updatestudent import *
from deletestudent import *
def studentsectionpage():
    win=Tk()
    win.geometry("900x900")
    Label(win,text="Student Section",fg="dark blue",font=("Arial",25)).place(x=270,y=30)
    Button(win,text="Add Student",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=addstudentpage).place(x=250,y=100)
    Button(win,text="View Student",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=report).place(x=250,y=200)
    Button(win,text="Update Student",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=updatestudentpage).place(x=250,y=300)
    Button(win,text="Delete Student",fg="red",bg="#E3F2FD",width=15,font=("Arial",22),command=deletestudentpage).place(x=250,y=400)

