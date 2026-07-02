#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
import datetime
year = datetime.datetime.now().year
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
    <title>Specialist Login</title>

    <script>
    function validateForm() {
        var email = document.forms[0]["email"].value;
        var password = document.forms[0]["password"].value;
        if (email == "" || password == "") {
            alert("Please fill all fields");
            return false;
        }
        return true;
    }
    </script>
</head>
""")
print(f"""
<body class="bg-light">

<div class="container">
    <div class="row justify-content-center align-items-center" style="min-height:100vh;">
        <div class="col-sm-10 col-md-8 col-lg-4">

            <div class="text-center mb-4">
                <h2 class="font-weight-bold text-dark"><i class="fas fa-user-graduate text-success"></i> ASK EXPERT</h2>
            </div>

            <div class="card border-0 shadow-lg rounded-lg">
                <div class="card-header bg-success text-white text-center py-3">
                    <h4 class="mb-0 font-weight-bold">Specialist Login</h4>
                </div>
                <div class="card-body p-4">
                    <form method="post" enctype="multipart/form-data" onsubmit="return validateForm()">

                        <div class="form-group">
                            <label class="font-weight-bold text-secondary small">EMAIL ADDRESS</label>
                            <div class="input-group shadow-sm">
                                <div class="input-group-prepend">
                                    <span class="input-group-text bg-white border-right-0 text-muted"><i class="fas fa-envelope"></i></span>
                                </div>
                                <input type="text" name="email" class="form-control border-left-0" placeholder="Enter Email or Phone" required>
                            </div>
                        </div>

                        <div class="form-group mb-2">
                            <label class="font-weight-bold text-secondary small">PASSWORD</label>
                            <div class="input-group shadow-sm">
                                <div class="input-group-prepend">
                                    <span class="input-group-text bg-white border-right-0 text-muted"><i class="fas fa-lock"></i></span>
                                </div>
                                <input type="password" name="password" class="form-control border-left-0" placeholder="Enter Password" required>
                            </div>
                        </div>

                        <div class="text-left mb-4">
                            <a href="Specialist_Forgot_Password.py" class="small font-weight-bold text-success">Forgot password?</a>
                        </div>

                        <div class="form-group">
                            <button type="submit" name="submit" value="Login" class="btn btn-success btn-block shadow font-weight-bold py-2">
                                Login Now
                            </button>
                        </div>

                        <div class="text-center mt-4">
                            <span class="small text-muted">Don't have an account?</span>
                            <a href="Specialist_Registration.py" class="small font-weight-bold text-success ml-1">Register</a>
                        </div>

                        <hr>
                        <div class="text-center">
                            <a href="Home_Page.py" class="text-decoration-none small text-muted">
                                <i class="fas fa-arrow-left"></i> Back to Home
                            </a>
                        </div>
                    </form>
                </div>
            </div>
            <p class="text-center text-muted mt-4 small">&copy; <span id="year">{year}</span> Ask Expert Portal | All Rights Reserved</p>
        </div>
    </div>
</div>

</body>
</html>
""")

form = cgi.FieldStorage()
Email = form.getvalue("email")
Password = form.getvalue("password")
Submit = form.getvalue("submit")

if Submit != None:
    q = """
    SELECT specialist_id, status FROM specialists 
    WHERE 
    (
        email=%s OR alt_email=%s 
        OR phone=%s OR alt_phone=%s
    )
    AND password=%s
    """
    cur.execute(q, (Email, Email, Email, Email, Password))
    res = cur.fetchone()

    if res:
        if res[1] == "blocked":
            print("""
            <script>
            alert('Your specialist account is blocked by admin. You cannot login.');
            location.href='Specialist_Login.py';
            </script>
            """)
        else:
            print(f"""
            <script>
            alert('Specialist Login Success'); 
            location.href='Specialist_dashboard.py?specialist_id={res[0]}&password={Password}';
            </script>
            """)
    else:
        print("""
        <script>
        alert('Incorrect Email or Password'); 
        location.href='Specialist_Login.py';
        </script>
        """)
