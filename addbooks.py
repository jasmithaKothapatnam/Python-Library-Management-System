
from tkinter import *
import sqlite3
import datetime
from tkinter import messagebox
from pathlib import Path

def sample():
    s = e1.get().strip()
    s1 = e2.get().strip()
    s2 = e3.get().strip()
    s3 = e4.get().strip()
    s4 = e5.get().strip()

    if not all([s, s1, s2, s3, s4]):
        messagebox.showwarning("Warning", "Please fill all fields.")
        return

    try:
        quantity = int(s4)

        if quantity < 0:
            messagebox.showwarning(
                "Warning", "Quantity cannot be negative."
            )
            return

        today = datetime.date.today().strftime("%d-%m-%y")

        db_path = Path(__file__).with_name("library.db")
        con = sqlite3.connect(db_path)
        cur = con.cursor()

        tup = (s, s1, s2, s3, quantity, 0, today)

        query = """
        INSERT INTO bookdetails
        (bookno, title, author, publisher, quantity, issued, issueddate)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """

        cur.execute(query, tup)
        con.commit()

        messagebox.showinfo("ADD Books", "Added Successfully!")

        e1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)
        e5.delete(0, END)

    except ValueError:
        messagebox.showerror(
            "Invalid Quantity", "Please enter a whole number for quantity."
        )

    except sqlite3.IntegrityError as err:
        messagebox.showerror("Database Error", str(err))

    except sqlite3.Error as err:
        messagebox.showerror("Database Error", str(err))

    finally:
        if 'con' in locals():
            con.close()


def addbookspage():
    win = Tk()
    win.geometry("900x900")

    global e1, e2, e3, e4, e5

    Label(win, text="Add Books", fg="dark blue",
          font=("Arial", 27)).place(x=250, y=50)

    Label(win, text="Book No:", fg="brown",
          font=("Arial", 22)).place(x=100, y=150)
    e1 = Entry(win, font=("Arial", 22))
    e1.place(x=300, y=150)

    Label(win, text="Title:", fg="brown",
          font=("Arial", 22)).place(x=100, y=220)
    e2 = Entry(win, font=("Arial", 22))
    e2.place(x=300, y=220)

    Label(win, text="Author:", fg="brown",
          font=("Arial", 22)).place(x=100, y=290)
    e3 = Entry(win, font=("Arial", 22))
    e3.place(x=300, y=290)

    Label(win, text="Publisher:", fg="brown",
          font=("Arial", 22)).place(x=100, y=360)
    e4 = Entry(win, font=("Arial", 22))
    e4.place(x=300, y=360)

    Label(win, text="Quantity:", fg="brown",
          font=("Arial", 22)).place(x=100, y=430)
    e5 = Entry(win, font=("Arial", 22))
    e5.place(x=300, y=430)

    Button(win, text="Add Books", fg="purple", bg="#E3F2FD",
           font=("Arial", 22), command=sample).place(x=250, y=540)

    win.mainloop()
