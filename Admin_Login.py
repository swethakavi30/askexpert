#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
import datetime
year = datetime.datetime.now().year
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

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
    <title>Admin Login</title>

    <script>
        function validateForm() {
            var user = document.forms["loginForm"]["username"].value;
            var pass = document.forms["loginForm"]["password"].value;

            if (user == "") {
                alert("Please Enter Username");
                return false;
            }
            if (pass == "") {
                alert("Please Enter Password");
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
    <div class="row justify-content-center align-items-center vh-100" style="min-height: 100vh;">
        <div class="col-sm-10 col-md-8 col-lg-4">

            <div class="text-center mb-4">
                <h2 class="font-weight-bold text-dark"><i class="fas fa-user-shield text-primary"></i> ASK EXPERT</h2>
            </div>

            <div class="card border-0 shadow-lg rounded-lg">
                <div class="card-header bg-primary text-white text-center py-3">
                    <h4 class="mb-0 font-weight-bold">Admin Login</h4>
                </div>
                <div class="card-body p-4">
                    <form name="loginForm" method="post" enctype="multipart/form-data" onsubmit="return validateForm()">

                        <div class="form-group">
                            <label class="font-weight-bold text-secondary small">USERNAME</label>
                            <div class="input-group">
                                <div class="input-group-prepend">
                                    <span class="input-group-text bg-white border-right-0">
                                    <i class="fas fa-user text-muted"></i></span>
                                </div>
                                <input type="text" name="username" 
                                class="form-control border-left-0" placeholder="Enter username" required>
                            </div>
                        </div>

                        <div class="form-group mb-4">
                            <label class="font-weight-bold text-secondary small">PASSWORD</label>
                            <div class="input-group">
                                <div class="input-group-prepend">
                                    <span class="input-group-text bg-white border-right-0">
                                    <i class="fas fa-lock text-muted"></i></span>
                                </div>
                                <input type="password" name="password" 
                                class="form-control border-left-0" placeholder="Enter password" required>
                            </div>
                        </div>

                        <div class="form-group">
                            <button type="submit" name="submit" value="Login" 
                            class="btn btn-primary btn-block shadow-sm font-weight-bold py-2">
                                Login to Dashboard
                            </button>
                        </div>

                        <div class="text-center">
                            <a href="Home_Page.py" class="text-decoration-none small text-muted">
                                <i class="fas fa-arrow-left"></i> Back to Home
                            </a>
                        </div>
                    </form>
                </div>
            </div>
            <p class="text-center text-muted mt-4 small">&copy; {year} Ask Expert Portal | All Rights Reserved</p>
        </div>
    </div>
</div>
</body>
</html>
""")

Username = form.getvalue("username")
Password = form.getvalue("password")
Submit = form.getvalue("submit")

if Submit != None:
    q = "SELECT * FROM admin WHERE username='%s' AND password='%s'" % (Username, Password)
    cur.execute(q)
    result = cur.fetchone()

    if result != None:
        print("""
        <script>
            alert("Admin Login Successful");
            location.href = "Admin_dashboard.py";
        </script>
        """)
    else:
        print("""
        <script>
            alert("Invalid Username or Password");
            location.href = "Admin_Login.py";
        </script>
        """)
