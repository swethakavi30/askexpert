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
    <title>User Login</title>

    <script>
    function validateForm() {
        var email = document.forms[0]["email"].value;
        var password = document.forms[0]["password"].value;
        if (email == "" || password == "") {
            alert("Please fill all fields");
            return false;
        }
        if (email.indexOf("@") == -1 || email.indexOf(".") == -1) {
            alert("Enter a valid email address");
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
                <h2 class="font-weight-bold text-dark"><i class="fas fa-users text-primary"></i> ASK EXPERT</h2>
            </div>

            <div class="card border-0 shadow-lg rounded-lg">
                <div class="card-header bg-dark text-white text-center py-3">
                    <h4 class="mb-0 font-weight-bold">User Login</h4>
                </div>
                <div class="card-body p-4">
                    <form method="post" onsubmit="return validateForm()">

                        <div class="form-group">
                            <label class="font-weight-bold text-secondary small">EMAIL ADDRESS</label>
                            <div class="input-group shadow-sm">
                                <div class="input-group-prepend">
                                    <span class="input-group-text bg-white border-right-0 text-muted"><i class="fas fa-envelope"></i></span>
                                </div>
                                <input type="email" name="email" class="form-control border-left-0" placeholder="Enter Email" required>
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
                            <a href="User_Forgot_Password.py" class="small font-weight-bold text-primary">Forgot password?</a>
                        </div>

                        <div class="form-group">
                            <button type="submit" name="submit" value="Login" class="btn btn-primary btn-block shadow font-weight-bold py-2">
                                Login to Account
                            </button>
                        </div>

                        <div class="text-center mt-4">
                            <span class="small text-muted">Don't have an account?</span>
                            <a href="User_Registration.py" class="small font-weight-bold text-primary ml-1">Create new</a>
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
            <p class="text-center text-muted mt-4 small">
&copy; {year} Ask Expert Portal | All Rights Reserved
</p>
  <script>
document.getElementById("year").innerHTML = new Date().getFullYear();
</script>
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

if Submit is not None:

    # prevent None errors
    if Email is None:
        Email = ""
    if Password is None:
        Password = ""

    q = """
    SELECT user_id, status FROM users 
    WHERE 
    (email=%s OR alt_email=%s OR phone=%s OR alt_phone=%s)
    AND password=%s
    """

    cur.execute(q, (Email, Email, Email, Email, Password))
    res = cur.fetchone()

    if res:
        if res[1].lower() == "blocked":
            print("""
            <script>
            alert('Your account is blocked by admin');
            window.location='User_Login.py';
            </script>
            """)
        else:
            print(f"""
            <script>
            alert('Login Success');
            window.location='User_Dashboard.py?user_id={res[0]}';
            </script>
            """)
    else:
        print("""
        <script>
        alert('Invalid Login');
        window.location='User_Login.py';
        </script>
        """)