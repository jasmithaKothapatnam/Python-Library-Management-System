from tkinter import *
from tkinter import messagebox
from adminsection import *
import sqlite3
def sample():
    s=e1.get()
    s1=e2.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from adminlogin"
        cur.execute(query)
        row=cur.fetchone()
        if(s==row[0] and s1==row[1]):
            r=messagebox.showinfo("login","Successfully login")
            if(r=="ok"):
                adminsectionpage()
        else:
            messagebox.showinfo("login","Please Try Again!!")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def adminloginformpage():
    win=Tk()
    win.geometry("900x900")
    global e1,e2
    Label(win,text="Admin Login Form",fg="dark blue",font=("Arial",25)).place(x=250,y=50)
    Label(win,text="username:",fg="red",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Label(win,text="password:",fg="red",font=("Arial",22)).place(x=100,y=250)
    e2=Entry(win,show="*",font=("Arial",22))
    e2.place(x=300,y=250)
    Button(win,text="Login",bg="#E3F2FD",fg="purple",font=("Arial",25),command=sample).place(x=330,y=350)
