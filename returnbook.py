from tkinter import *
import sqlite3
from tkinter import messagebox
def sample():
    s=e1.get()
    s1=e2.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from issuedbooks"
        cur.execute(query)
        rec=cur.fetchall()
        p=0
        for row in rec:
            if(int(s1)==int(row[2])):
                p=1
                break
        q1="select * from issuedbooks"
        cur.execute(q1)
        rec1=cur.fetchall()
        q=0
        for row in rec1:
            if(int(s)==int(row[1])):
                q=1
                break
        if(p==1 and q==1):
            tup=(s1,)
            q3="delete from issuedbooks where sid=?"
            cur.execute(q3,tup)
            con.commit()
            t=(s,)
            q1="select quantity,issued from bookdetails where bookno=?"
            cur.execute(q1,t)
            row=cur.fetchone()
            qty=int(row[0])
            issue=int(row[1])
            q2="update bookdetails set quantity=?,issued=? where bookno=?"
            t1=(qty+1,issue-1,s)
            cur.execute(q2,t1)
            con.commit()
            messagebox.showinfo("Return Book","Returned Successfully")
        else:
             messagebox.showinfo("Return Book","Incorrect Book no or student Id")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def returnbookpage():
    win=Tk()
    win.geometry("1000x1000")
    global e1,e2
    Label(win,text="Return Book",fg="dark blue",font=("Arial",27)).place(x=300,y=50)
    Label(win,text="Book No:",fg="brown",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Label(win,text="Student Id:",fg="brown",font=("Arial",22)).place(x=100,y=250)
    e2=Entry(win,font=("Arial",22))
    e2.place(x=300,y=250)
    Button(win,text="Return Book",fg="purple",bg="#E3F2FD",font=("Arial",22),command=sample).place(x=300,y=320)
    Label(win,text="Note:check the book properly!",fg="red",font=("Arial",22)).place(x=100,y=420)

