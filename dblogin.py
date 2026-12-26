import sqlite3
def dbloginpage():
    try:
        con=sqlite3.connect("library.db")
        cur=con.cursor()
        query="select * from adminlogin"
        cur.execute(query)
        print("username password")
        row=cur.fetchone()
        print(row[0],row[1])
    except sqlite3.Error as err:
        print(err)
    finally:
        con.close()
dbloginpage()
