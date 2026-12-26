from tkinter import *
from tkinter import messagebox
from librariansection import *
import sqlite3
def sample():
    uname=e1.get()
    upass=e2.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from librarian"
        cur.execute(query)
        records=cur.fetchall()
        p=0
        for row in records:
            if(uname==row[1] and upass==row[2]):
                p=1
                break
        if(p==1):
            r=messagebox.showinfo("login","Successfully login")
            if(r=="ok"):
                librariansectionpage()
        else:
            messagebox.showinfo("login","Please Try Again!!")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def librarianloginformpage():
    win=Tk()
    win.geometry("900x900")
    global e1,e2
    Label(win,text="Librarian Login Form",fg="dark blue",font=("Arial",25)).place(x=200,y=50)
    Label(win,text="username:",fg="red",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Label(win,text="password:",fg="red",font=("Arial",22)).place(x=100,y=250)
    e2=Entry(win,show="*",font=("Arial",22))
    e2.place(x=300,y=250)
    Button(win,text="Login",fg="purple",bg="#E3F2FD",font=("Arial",25),command=sample).place(x=300,y=350)


