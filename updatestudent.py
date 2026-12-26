from tkinter import *
from tkinter import messagebox
import sqlite3
def sample():
    s=e1.get()
    s1=e2.get()
    s2=e3.get()
    s3=e4.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s1,s2,s3,s)
        query="update studentdetails set sname=?,contact=?,branch=? where sid=?"
        cur.execute(query,tup)
        con.commit()
        messagebox.showinfo("Update Student","Updated Successfully")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def getdetails():
    s=e1.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s,)
        query="select * from studentdetails where sid=?"
        cur.execute(query,tup)
        con.commit()
        row=cur.fetchone()
        if row:
            e2.insert(0,str(row[1]))
            e3.insert(0,str(row[2]))
            e4.insert(0,str(row[3]))
        else:
            messagebox.showinfo("Update Student","Incorrect Id")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def updatestudentpage():
    win=Tk()
    win.geometry("900x900")
    global e1,e2,e3,e4
    Label(win,text="Update Student details",fg="dark blue",font=("Arial",25)).place(x=250,y=30)
    Label(win,text="Student Id:",fg="brown",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Button(win,text="Get Details",fg="purple",bg="#E3F2FD",width=10,font=("Arial",19),command=getdetails).place(x=650,y=140)
    Label(win,text="Student Name:",fg="brown",font=("Arial",22)).place(x=100,y=220)
    e2=Entry(win,font=("Arial",22))
    e2.place(x=300,y=220)
    Label(win,text="Contact:",fg="brown",font=("Arial",22)).place(x=100,y=290)
    e3=Entry(win,font=("Arial",22))
    e3.place(x=300,y=290)
    Label(win,text="Branch:",fg="brown",font=("Arial",22)).place(x=100,y=360)
    e4=Entry(win,font=("Arial",22))
    e4.place(x=300,y=360)
    Button(win,text="Update Student",fg="purple",bg="#E3F2FD",width=15,font=("Arial",22),command=sample).place(x=250,y=450)

