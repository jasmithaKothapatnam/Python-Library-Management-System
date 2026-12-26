from tkinter import *
from tkinter import messagebox
import sqlite3
def sample():
    s=e1.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from librarian"
        cur.execute(query)
        con.commit()
        records=cur.fetchall()
        p=0
        for row in records:
            if(int(s)==row[0]):
                p=1
                break
        if(p==1):
            tup=(s,)
            query1="delete from librarian where id=?"
            cur.execute(query1,tup)
            con.commit()
            messagebox.showinfo("Delete librarian","Deleted Successfully")
        else:
            messagebox.showinfo("Delete librarian","Invalid Id!!")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def deletelibrarianpage():
    win=Tk()
    win.geometry("900x900")
    global e1
    Label(win,text="Enter Id:",fg="red",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Button(win,text="Delete",fg="purple",bg="#E3F2FD",font=("Arial",25),command=sample).place(x=350,y=270)

