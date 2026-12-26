from tkinter import *
import sqlite3
import datetime
from tkinter import messagebox
def sample():
    s=e1.get()
    s1=e2.get()
    s2=e3.get()
    s3=e4.get()
    today=datetime.date.today().strftime("%d-%m-%y")
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s,s1,s2,s3,today)
        query="insert into issuedbooks(bookno,sid,sname,contact,issueddate) values(?,?,?,?,?)"
        cur.execute(query,tup)
        con.commit()
        t=(s,)
        q1="select quantity,issued from bookdetails where bookno=?"
        cur.execute(q1,t)
        row=cur.fetchone()
        qty=int(row[0])
        issue=int(row[1])
        q2="update bookdetails set quantity=?,issued=? where bookno=?"
        t1=(qty-1,issue+1,s)
        cur.execute(q2,t1)
        con.commit()
        messagebox.showinfo("Issue Books","Issued Successfully")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def getdetails():
    s=e1.get()
    s1=e2.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from studentdetails"
        cur.execute(query)
        rec=cur.fetchall()
        p=0
        for row in rec:
            if(int(s1)==int(row[0])):
                p=1
                name=row[1]
                cont=row[2]
                break
        q1="select * from bookdetails"
        cur.execute(q1)
        rec1=cur.fetchall()
        q=0
        for row in rec1:
            if(int(s)==int(row[1])):
                q=1
                break
        if(p==1 and q==1):
            e3.insert(0,str(name))
            e4.insert(0,str(cont))
        else:
             messagebox.showinfo("Issue Book","Incorrect Book no or student Id")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def issuebookpage():
    win=Tk()
    win.geometry("1000x1000")
    global e1,e2,e3,e4
    Label(win,text="Issue Book",fg="dark blue",font=("Arial",27)).place(x=350,y=50)
    Label(win,text="Book No:",fg="brown",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=400,y=150)
    Label(win,text="Student Id:",fg="brown",font=("Arial",22)).place(x=100,y=220)
    e2=Entry(win,font=("Arial",22))
    e2.place(x=400,y=220)
    Button(win,text="Get Details",fg="purple",bg="#E3F2FD",font=("Arial",19),command=getdetails).place(x=770,y=210)
    Label(win,text="Student Name:",fg="brown",font=("Arial",22)).place(x=100,y=290)
    e3=Entry(win,font=("Arial",22))
    e3.place(x=400,y=290)
    Label(win,text="Student Contact:",fg="brown",font=("Arial",22)).place(x=100,y=360)
    e4=Entry(win,font=("Arial",22))
    e4.place(x=400,y=360)
    Button(win,text="Issue Book",fg="purple",bg="#E3F2FD",font=("Arial",22),command=sample).place(x=350,y=450)
    Label(win,text="Note:Please check Student ID carefully before issuing book!",fg="red",font=("Arial",22)).place(x=100,y=570)


