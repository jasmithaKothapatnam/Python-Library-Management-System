from tkinter import *
import sqlite3
from tkinter import messagebox
def sample():
    s=e1.get()
    s1=e2.get()
    s2=e3.get()
    s3=e4.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s,s1,s2,s3)
        query="insert into studentdetails values(?,?,?,?)"
        cur.execute(query,tup)
        con.commit()
        messagebox.showinfo("ADD Student","Added Successfully")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def addstudentpage():
    win=Tk()
    win.geometry("900x900")
    global e1,e2,e3,e4
    Label(win,text="Add Student",fg="dark blue",font=("Arial",27)).place(x=250,y=50)
    Label(win,text="Student ID:",fg="brown",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Label(win,text="Student Name:",fg="brown",font=("Arial",22)).place(x=100,y=220)
    e2=Entry(win,font=("Arial",22))
    e2.place(x=300,y=220)
    Label(win,text="Contact:",fg="brown",font=("Arial",22)).place(x=100,y=290)
    e3=Entry(win,font=("Arial",22))
    e3.place(x=300,y=290)
    Label(win,text="Branch:",fg="brown",font=("Arial",22)).place(x=100,y=360)
    e4=Entry(win,font=("Arial",22))
    e4.place(x=300,y=360)
    Button(win,text="Add Student",fg="purple",bg="#E3F2FD",font=("Arial",22),command=sample).place(x=270,y=430)


