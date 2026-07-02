#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html \r\n\r\n""")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")

cur.execute("SELECT status FROM users WHERE user_id=%s", (User_id,))
res = cur.fetchone()

if res and str(res[0]).lower() == "blocked":
    print("""
    <script>
    alert('Account blocked by Admin. Logging out...');
    window.location='User_Login.py';
    </script>
    """)
    import sys
    sys.exit()

if form.getvalue("changepassword"):
    old_password = form.getvalue("old_password")
    new_password = form.getvalue("password")
    confirm_password = form.getvalue("confirm_password")

    cur.execute("SELECT password FROM users WHERE user_id=%s", (User_id,))
    db_password = cur.fetchone()[0]

    if old_password != db_password:
        print("<script>alert('Old password is incorrect');</script>")

    elif new_password == old_password:
        print("<script>alert('New password should not be same as old password');</script>")

    elif new_password != confirm_password:
        print("<script>alert('New password and confirm password must match');</script>")

    else:
        cur.execute("UPDATE users SET password=%s WHERE user_id=%s", (new_password, User_id))
        con.commit()
        print("<script>alert('Password updated successfully');</script>")

q = "select name, email, phone, profile_image, password from users where user_id=%s"
cur.execute(q, (User_id,))
res = cur.fetchall()

q = """SELECT * FROM users WHERE user_id='%s' """ %(User_id)
cur.execute(q)
user_data = cur.fetchone()

for i in res:
    name, email, phone, profile_image, password = i

    print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>User Profile</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script> 

<style>
body {
    background: linear-gradient(to right, #eef2f3, #ffffff);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}

/* FIXED SIDEBAR */
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 240px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #1a252f);
    overflow-y: auto;
    z-index: 1000;
}

/* MAIN CONTENT SCROLL */
.main-content {
    margin-left: 240px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}

/* MOBILE */
@media (max-width:768px){
    .sidebar {
        left: -240px;
        transition: 0.3s;
    }
    .sidebar.active {
        left: 0;
    }
    .main-content {
        margin-left: 0;
    }
}

.sidebar a {
    color: #ddd;
    display: block;
    padding: 12px 20px;
    text-decoration: none;
}
.sidebar a:hover,
.sidebar a.active {
    background: rgba(255,255,255,0.1);
    color: #fff;
}

.user-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    border: 3px solid #fff;
}

.profile-card {
    background: #ffffff;
    border-radius: 20px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    padding: 30px;
    margin-top: 50px;
}

.profile-img {
    width: 150px;
    height: 150px;
    border-radius: 50%;
}
</style>

<script>
function toggleSidebar(){
    document.getElementById("sidebar").classList.toggle("active");
}

function validatePwd() {
    let oldPwd = document.getElementById("oldPwd").value;
    let newPwd = document.getElementById("newPwd").value;
    let confirmPwd = document.getElementById("confirmPwd").value;

    if(oldPwd === newPwd) {
        alert("New password must not be same as old password");
        return false;
    }

    let pattern = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[@$!%*?&]).{8,}$/;

    if(!pattern.test(newPwd)) {
        alert("Password must have uppercase, lowercase, number & symbol");
        return false;
    }

    if(newPwd !== confirmPwd) {
        alert("Passwords do not match");
        return false;
    }

    return true;
}
</script>

</head>
""")

    print(f"""
<body>

<nav class="navbar navbar-dark bg-dark d-md-none">
<button class="navbar-toggler" onclick="toggleSidebar()">
<span class="navbar-toggler-icon"></span>
</button>
</nav>

<div class="sidebar" id="sidebar">
<div class="text-center py-3 border-bottom">
<img src="images/{user_data[13]}" class="user-img mb-2">
<h6 class="text-white">{user_data[1]}</h6>
</div>

<a href="User_Dashboard.py?user_id={User_id}">
<i class="fas fa-home mr-2"></i>Dashboard</a>

<a href="User_All_QA.py?user_id={User_id}">
<i class="fas fa-database mr-2"></i>Q&A Records</a>

<a href="User_Profile.py?user_id={User_id}">
<i class="fas fa-user mr-2"></i>Profile</a>

<a href="User_Ask_Questions.py?user_id={User_id}">
<i class="fas fa-pen mr-2"></i>Ask Question</a>

<a href="User_My_Questions.py?user_id={User_id}">
<i class="fas fa-list mr-2"></i>My Q&A</a>

<a href="Users_To_Chat.py?user_id={User_id}">
<i class="fas fa-comments mr-2"></i>Chat</a>

<a href="Home_Page.py" class="text-danger mt-4">
<i class="fas fa-sign-out-alt mr-2"></i>Logout</a>
</div>

<div class="main-content">

<div class="container">
<div class="row justify-content-center">
<div class="col-12 col-sm-10 col-md-8 col-lg-5">
<div class="profile-card text-center">

<img src="./images/{profile_image}" class="profile-img mb-3">

<h3>{name}</h3>
<p>{email}</p>

<button class="btn btn-primary" data-toggle="modal" data-target="#editProfileModal{User_id}">
Edit Profile
</button>

<button class="btn btn-secondary" data-toggle="modal" data-target="#changePasswordModal{User_id}">
Security
</button>

</div>
</div>
</div>
</div>

<!-- EDIT PROFILE MODAL -->
<div class="modal fade" id="editProfileModal{User_id}">
<div class="modal-dialog modal-dialog-centered">
<div class="modal-content">
<form method="post" enctype="multipart/form-data">

<div class="modal-header">
<h5 class="modal-title">Update Profile</h5>
<button type="button" class="close" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body">
<label for="name">Name:</label>
<input type="text" name="name" value="{name}" class="form-control mb-2" required>
<label for="image">Upload Image:</label>
<input type="file" name="image" class="form-control">
</div>

<div class="modal-footer">
<input type="submit" name="updateprofile" value="Save Changes" class="btn btn-success btn-block">
</div>

</form>
</div>
</div>
</div>

<!-- CHANGE PASSWORD MODAL -->
<div class="modal fade" id="changePasswordModal{User_id}">
<div class="modal-dialog modal-dialog-centered">
<div class="modal-content">

<form method="post" onsubmit="return validatePwd()">

<div class="modal-header">
<h5 class="modal-title">Change Password</h5>
<button type="button" class="close" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body">
<label for="password">Old Password:</label>
<input type="password" id="oldPwd" name="old_password" class="form-control mb-2" placeholder="Old Password" required>
<label for="password">New Password:</label>
<input type="password" id="newPwd" name="password" class="form-control mb-2" placeholder="New Password" required>
<label for="password">Confirm Password:</label>
<input type="password" id="confirmPwd" name="confirm_password" class="form-control" placeholder="Confirm Password" required>
</div>

<div class="modal-footer">
<input type="submit" name="changepassword" value="Update Password" class="btn btn-dark btn-block">
</div>

</form>

</div>
</div>
</div>

</div>

<script>
function checkBlockedStatus() {{
    fetch("Check_User_Block_Status.py?user_id={User_id}")
    .then(response => response.text())
    .then(data => {{
        if (data.includes("blocked")) {{
            alert("Your account has been blocked by admin. You are logged out.");
            window.location.href = "User_Login.py";
        }}
    }});
}}

setInterval(checkBlockedStatus, 5000);
</script>

</body>
</html>
""")
