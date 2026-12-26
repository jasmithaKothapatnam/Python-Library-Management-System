from tkinter import *
import sqlite3
from tkinter import messagebox
def sample():
    s=e1.get()
    s1=e2.get()
    s2=e3.get()
    s3=e4.get()
    s4=e5.get()
    s5=e6.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s,s1,s2,s3,s4,s5)
        query="insert into librarian(name,password,email,address,city,contactno) values(?,?,?,?,?,?)"
        cur.execute(query,tup)
        con.commit()
        messagebox.showinfo("ADD librarian","Added Successfully")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def addlibrarianpage():
    win=Tk()
    win.geometry("900x900")
    global e1,e2,e3,e4,e5,e6
    Label(win,text="Add Librarian",fg="dark blue",font=("Arial",27)).place(x=280,y=60)
    Label(win,text="username:",fg="brown",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Label(win,text="password:",fg="brown",font=("Arial",22)).place(x=100,y=220)
    e2=Entry(win,font=("Arial",22))
    e2.place(x=300,y=220)
    Label(win,text="e-mail:",fg="brown",font=("Arial",22)).place(x=100,y=290)
    e3=Entry(win,font=("Arial",22))
    e3.place(x=300,y=290)
    Label(win,text="Address:",fg="brown",font=("Arial",22)).place(x=100,y=360)
    e4=Entry(win,font=("Arial",22))
    e4.place(x=300,y=360)
    Label(win,text="City:",fg="brown",font=("Arial",22)).place(x=100,y=430)
    e5=Entry(win,font=("Arial",22))
    e5.place(x=300,y=430)
    Label(win,text="Contact No:",fg="brown",font=("Arial",22)).place(x=100,y=500)
    e6=Entry(win,font=("Arial",22))
    e6.place(x=300,y=500)
    Button(win,text="Add Librarian",fg="purple",bg="#E3F2FD",font=("Arial",22),command=sample).place(x=280,y=570)


