#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql, string, random, smtplib
from datetime import datetime
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
q = """select * from specialists where status='Approved' """
cur.execute(q)
res = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
    <title>Autogenerate Password</title>
    <style>
            body {
                font-family: Arial;
                background-color: #f2f2f2;
            }
            h2 {
                text-align: center;
            }
            table {
                border-collapse: collapse;
                width: 80%;
                margin: auto;
                background-color: white;
            }
            th {
                background-color: #343a40;
                color: white;
                padding: 10px;
            }
            td {
                padding: 8px;
                text-align: center;
            }
        </style>
</head>
<body>
<h2>Password Generate - Specialist Table</h2>

<div class="container mt-4">
<div class="table-responsive">
<table class="table table-bordered table-striped table-hover">

        <tr>
            <th>sino</th>
            <th>specialist_id</th>
            <th>name</th>
            <th>email</th>
            <th>phone</th>
            <th>profile_image</th>
            <th>Category</th>
            <th>qualification</th>
            <th>date_of_birth</th>
            <th>Street</th>
            <th>City</th>
            <th>State</th>
            <th>Pincode</th>
            <th>work_id</th>
            <th>college_university</th>
            <th>alt_email</th>
            <th>alt_phone</th>
            <th>status</th>
            <th>created_at</th>
            <th>username</th>
            <th>password</th>
            <th>Authenticate</th>
        </tr>
    """)

sino = 0
for i in res:
    Name = i[1]
    Phone = i[3]
    Email = i[2]

    timestamp_string = str(i[17])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
    formatted_date = datetime_object.strftime("%d-%m-%Y %H:%M:%S")
    sino += 1

    print(f"""
        <tr>
            <td>{sino}</td>
            <td>{i[0]}</td>
            <td>{i[1]}</td>
            <td>{i[2]}</td>
            <td>{i[3]}</td>
            <td>{i[4]}</td>
            <td>{i[5]}</td>
            <td>{i[6]}</td>
            <td>{i[7]}</td>
            <td>{i[8]}</td>
            <td>{i[9]}</td>
            <td>{i[10]}</td>
            <td>{i[11]}</td>
            <td>{i[12]}</td>
            <td>{i[13]}</td>
            <td>{i[14]}</td>
            <td>{i[15]}</td>
            <td>{i[16]}</td>
            <td>{formatted_date}</td>
            <td>{i[18]}</td>
            <td>{i[19]}</td>
            <td>
                <button type="button" class="btn btn-primary" data-toggle="modal" data-target="#myModal{i[0]}">Generate</button>
            </td>
        </tr>
    """)

    def generate_random_string(length):
        characters = string.ascii_letters
        numbers = string.digits
        random_chars = random.choices(characters + numbers, k=length)
        return ''.join(random_chars)

    user_number = i[0]
    username = f"Welcome{user_number}"
    password = Name[0:2] + Phone[1:4] + generate_random_string(2)

    print(f"""
    <div class="modal" id="myModal{i[0]}">
    <div class="modal-dialog">
        <div class="modal-content">
            <form method="post">

            <div class="modal-header">
                <h5 class="modal-title">Password Generation</h5>
                <button type="button" class="close" data-dismiss="modal">&times;</button>
            </div>

            <div class="modal-body">
                <input type="hidden" name="specialist_id" value="{i[0]}">
            </div>
            <div class="modal-body">
                <label>Username</label>
                <input type="text" name="username" value="{username}">
            </div>
            <div class="modal-body">
                <label>Password</label>
                <input type="password" class="form-control" name="password" value="{password}">

            </div>
            <div class="modal-body">
                <input type="hidden" name="email" value="{i[2]}">
            </div>

            <div class="modal-footer">
                <input type="submit" name="submit" value="Accepted" class="btn btn-success">
                <input type="submit" name="reject" value="Rejected" class="btn btn-danger">
            </div>

            </form>
        </div>
    </div>
    </div>
    """)

print("""
</table>
</div>
</div>
</body>
</html>
""")

Specialist_id = form.getvalue("specialist_id")
Specialist_id = Specialist_id[0]
Username = form.getvalue("username")
Password = form.getvalue("password")
Email = form.getvalue("email")
Phone = form.getvalue("phone")
Submit = form.getvalue("submit")
Reject = form.getvalue("reject")

if Submit != None:
    r = """UPDATE specialists SET username='%s',password='%s' WHERE specialist_id=%s """ % (Username, Password, Specialist_id)
    cur.execute(r)
    con.commit()

    if Email != None:
        e = """ select * from specialists where specialist_id=%s """ %(Specialist_id)
        cur.execute(e)
        res = cur.fetchone()
        con.commit()
        if res != None:
            fromadd = 'swethakavi30@gmail.com'
            ppassword = 'zywl jqnw zoxm cstw'
            toadd = Email
            subject = "Specialist Account Approved"
            body = f"""Hello {Username},Your Specialist account has been approved.
            User ID :{Specialist_id}
            Username : {Username}
            Password : {Password} 
            Thank you."""
            msg = """Subject: %s \n\n%s""" % (subject, body)
            server = smtplib.SMTP("smtp.gmail.com:587")
            server.ehlo()
            server.starttls()
            server.login(fromadd, ppassword)
            server.sendmail(fromadd, toadd, msg)
            server.quit()
            print("""
                    <script>
                    alert("Specialist Approved & Email Sent");
                    location.href="Specialist_Login.py?specialist_id=%s";
                    </script>
                """ % (Specialist_id))

        else:
            print("""
                    <script>
                    alert("Incorrect Email id or password")
                    location.href="Specialist_Auto_Gen.py?specialist_id=%s"
                    </script>
                    """)

if Reject != None:
    a = """UPDATE specialists SET status="rejected" WHERE specialist_id=%s """ % (Specialist_id)
    cur.execute(a)
    con.commit()

    if Email != None:
        e = """ select * from specialists where specialist_id=%s """ %(Specialist_id)
        cur.execute(e)
        res = cur.fetchone()
        con.commit()
        if res != None:
            fromadd = 'swethakavi30@gmail.com'
            ppassword = 'syhi qfne uoqv unzz'
            toadd = Email
            subject = "Specialist Registration Rejected"
            body = f"""Hello {Username},Your Specialist registration has been rejected.
            User ID :{Specialist_id}
            Email ID :{Email}
            Phone : {Phone}
            Thank you."""
            msg = """Subject: %s \n\n%s""" % (subject, body)
            server = smtplib.SMTP("smtp.gmail.com:587")
            server.ehlo()
            server.starttls()
            server.login(fromadd, ppassword)
            server.sendmail(fromadd, toadd, msg)
            server.quit()
            print("""
                    <script>
                    alert("Specialist Rejected & Email Sent");
                    location.href="Specialist_Auto_Gen.py";
                    </script>
                    """)


