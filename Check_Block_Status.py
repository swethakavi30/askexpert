#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
import pymysql, cgi

print("Content-type: text/plain\r\n\r\n")  # must be plain text

con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
Specialist_id = form.getvalue("specialist_id")
session_password = form.getvalue("password")

if not Specialist_id:
    print("invalid")
    exit()

cur.execute("SELECT status, password FROM specialists WHERE specialist_id=%s", (Specialist_id,))
row = cur.fetchone()

if row:
    status, db_password = row

    if status.lower() == "blocked":
        print("blocked")
    elif db_password != session_password:
        print("password_changed")
    else:
        print("active")
else:
    print("invalid")