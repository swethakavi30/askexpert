#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html \r\n\r\n")
import cgi, cgitb, pymysql, smtplib
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
    <title>Specialist Forgot Password</title>
</head>
<body class="bg-light">

<div class="container">
    <div class="row justify-content-center align-items-center" style="min-height:100vh;">
        <div class="col-md-4">

            <div class="card shadow">
                <div class="card-header text-center bg-dark text-white">
                    <h4>Forgot Password</h4>
                </div>

                <div class="card-body">
                    <form method="post">

                        <div class="form-group">
                            <label>Email</label>
                            <input type="email" name="email" class="form-control" placeholder="Enter registered email" required>
                        </div>

                        <div class="text-right mb-2">
                            <a href="#" data-toggle="modal" data-target="#forgotEmailModal">Forgot Email?</a>
                        </div>

                        <input type="submit" name="submit" value="Send Email" class="btn btn-dark btn-block">

                    </form>
                </div>
            </div>

        </div>
    </div>
</div>

<!-- Forgot Email Modal -->
<div class="modal fade" id="forgotEmailModal">
    <div class="modal-dialog">
        <div class="modal-content">

            <div class="modal-header bg-dark text-white">
                <h5 class="modal-title">Recover Email</h5>
                <button type="button" class="close text-white" data-dismiss="modal">&times;</button>
            </div>

            <div class="modal-body">
                <form method="post">
                    <div class="form-group">
                        <label>Phone Number</label>
                        <input type="text" name="phone" class="form-control" placeholder="Enter registered phone number" required>
                    </div>

                    <input type="submit" name="recover_email" value="Recover Email" class="btn btn-dark btn-block">
                </form>
            </div>

        </div>
    </div>
</div>

</body>
</html>
""")

form = cgi.FieldStorage()

email = form.getvalue("email")
submit = form.getvalue("submit")

if submit != None:

    q = "SELECT specialist_id, name, email, password, status FROM specialists WHERE email=%s"
    cur.execute(q, (email,))
    res = cur.fetchone()

    if res != None:
        specialist_id = res[0]
        name = res[1]
        email = res[2]
        password = res[3]
        status = res[4].lower()

        if status == 'rejected':
            print("""
                <script>
                    alert("Your account was rejected. You cannot reset the password.");
                    location.href="Specialist_Login.py";
                </script>
            """)

        elif status == 'blocked':
            print("""
                <script>
                    alert("Your account is blocked. You cannot reset the password.");
                    location.href="Specialist_Login.py";
                </script>
            """)

        else:
            try:
                fromadd = "swethakavi30@gmail.com"
                ppassword = "zywl jqnw zoxm cstw"
                toadd = email
                subject = "Password Recovery - Ask Expert"
                body = f"""
                Hello {name},
                Your account details:
                Email    : {email}
                Password : {password}
                Please keep this information safe.         
                - Ask Expert Team
                """
                msg = f"Subject: {subject}\n\n{body}"
                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(fromadd, ppassword)
                server.sendmail(fromadd, toadd, msg)
                server.quit()

                print("""
                    <script>
                        alert("Password sent to your email successfully");
                        location.href="Specialist_Login.py";
                    </script>
                """)

            except Exception as e:
                print("""
                    <script>
                        alert("Error sending email. Check internet or email settings.");
                    </script>
                """)

    else:
        print("""
            <script>
                alert("Email not registered");
                location.href="Specialist_Forgot_Password.py";
            </script>
        """)

phone = form.getvalue("phone")
recover_email = form.getvalue("recover_email")

if recover_email != None:

    q = "SELECT name, email FROM specialists WHERE phone=%s"
    cur.execute(q, (phone,))
    res = cur.fetchone()

    if res != None:
        name = res[0]
        email = res[1]

        fromadd = "swethakavi30@gmail.com"
        ppassword = "zywl jqnw zoxm cstw"
        toadd = email
        subject = "Recover Email - Specialist Account"
        body = f"""Hello {name},
        Your registered email is: {email}"""
        msg = f"Subject: {subject}\n\n{body}"
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(fromadd, ppassword)
        server.sendmail(fromadd, toadd, msg)
        server.quit()

        print("""
            <script>
                alert("Your email has been sent successfully");
                location.href="Specialist_Login.py";
            </script>
        """)

    else:
        print("""
            <script>
                alert("Phone number not found");
                location.href="Specialist_Forgot_Password.py";
            </script>
        """)