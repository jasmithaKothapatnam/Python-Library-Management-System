from tkinter import *
from tkinter import messagebox
import sqlite3
def sample():
    s=e1.get()
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        tup=(s,)
        query="delete from bookdetails where id=?"
        cur.execute(query,tup)
        con.commit()
        messagebox.showinfo("Delete book","Deleted Successfully")
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
def deletebookpage():
    win=Tk()
    win.geometry("900x900")
    global e1
    Label(win,text="Enter Id:",font=("Arial",22)).place(x=100,y=150)
    e1=Entry(win,font=("Arial",22))
    e1.place(x=300,y=150)
    Button(win,text="Delete",bg="#E3F2FD",font=("Arial",25),command=sample).place(x=350,y=270)
deletebookpage()
