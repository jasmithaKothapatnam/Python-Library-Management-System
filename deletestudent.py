from tkinter import *
from tkinter import messagebox
import sqlite3
def sample():
    s=e1.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from studentdetails"
        cur.execute(query)
        con.commit()
        records=cur.fetchall()
        p=0
        for row in records:
            if(s==row[0]):
                p=1
                break
        if(p==1):
            tup=(s,)
            query1="delete from studentdetails where sid=?"
            cur.execute(query1,tup)
            con.commit()
            messagebox.showinfo("Delete Student","Deleted Successfully")
        else:
            messagebox.showinfo("Delete Student","Invalid Id!!")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def deletestudentpage():
    win=Tk()
    win.geometry("900x900")
    global e1
    Label(win,text="Delete Student details",fg="dark blue",font=("Arial",25)).place(x=250,y=30)
    Label(win,text="Student Id:",fg="red",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Button(win,text="Delete Student",fg="purple",bg="#E3F2FD",width=15,font=("Arial",22),command=sample).place(x=250,y=250)

