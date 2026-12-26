import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("library.db")

con = sqlite3.connect(db_path)
cur = con.cursor()

cur.execute(
    "SELECT * FROM adminlogin WHERE username = ?",
    ("jasmitha",)
)

if cur.fetchone():
    cur.execute(
        "UPDATE adminlogin SET password = ? WHERE username = ?",
        ("jas123", "jasmitha")
    )
else:
    cur.execute(
        "INSERT INTO adminlogin (username, password) VALUES (?, ?)",
        ("jasmitha", "jas123")
    )

con.commit()
con.close()

print("Admin login created successfully!")
