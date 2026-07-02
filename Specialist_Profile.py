#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("""Content-type: text/html \r\n\r\n""")
import cgi, cgitb, pymysql, os
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
Specialist_id = form.getvalue("specialist_id")
session_password = form.getvalue("password")

# ===== CHECK BLOCK STATUS & PASSWORD CHANGE =====
if not Specialist_id:
    print("""
    <script>
    alert("Session expired. Please login again.");
    window.location.href="Specialist_Login.py";
    </script>
    """)
    exit()

# ===== CHECK BLOCK STATUS & PASSWORD CHANGE =====
cur.execute("SELECT status, password FROM specialists WHERE specialist_id=%s", (Specialist_id,))
res = cur.fetchone()

if res:
    status, db_password = res

    if status == "blocked":
        print("""
        <script>
        alert('Your account has been blocked by admin. You are logged out.');
        window.location.href='Specialist_Login.py';
        </script>
        """)
        exit()

    if db_password != session_password:
        print("""
        <script>
        alert("Your password has been changed by admin. Please login again.");
        window.location.href="Specialist_Login.py";
        </script>
        """)
        exit()

else:
    print("""
    <script>
    alert("Session expired. Please login again.");
    window.location.href="Specialist_Login.py";
    </script>
    """)
    exit()

# ===== PROFILE UPDATE =====
if form.getvalue("updateprofile"):
    name = form.getvalue("name")

    fileitem = form["image"] if "image" in form else None

    if fileitem is not None and fileitem.filename:
        fn = os.path.basename(fileitem.filename)
        filepath = os.path.join("images", fn)

        with open(filepath, 'wb') as f:
            f.write(fileitem.file.read())

        cur.execute(
            "UPDATE specialists SET name=%s, profile_image=%s WHERE specialist_id=%s",
            (name, fn, Specialist_id)
        )
        spec_img = fn
    else:
        cur.execute(
            "UPDATE specialists SET name=%s WHERE specialist_id=%s",
            (name, Specialist_id)
        )

    con.commit()
    print("<script>alert('Profile updated successfully');</script>")

# ===== PASSWORD CHANGE =====
if form.getvalue("changepassword"):
    old_password = form.getvalue("old_password")
    new_password = form.getvalue("password")
    confirm_password = form.getvalue("confirm_password")

    cur.execute("SELECT password FROM specialists WHERE specialist_id=%s", (Specialist_id,))
    row = cur.fetchone()

    if not row:
        print("<script>alert('User not found');</script>")
    else:
        db_password = row[0]

        if old_password != db_password:
            print("<script>alert('Old password is incorrect');</script>")
        elif new_password == old_password:
            print("<script>alert('New password should not be same as old password');</script>")
        elif new_password != confirm_password:
            print("<script>alert('Passwords do not match');</script>")
        else:
            cur.execute("UPDATE specialists SET password=%s WHERE specialist_id=%s", (new_password, Specialist_id))
            con.commit()
            print("<script>alert('Password updated successfully');</script>")

cur.execute("SELECT * FROM specialists WHERE specialist_id=%s", (Specialist_id,))
spec_data = cur.fetchone()

spec_name = spec_data[1]
spec_img = spec_data[4]
spec_email = spec_data[2]
spec_phone = spec_data[3]

print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Specialist Profile</title>

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<style>
body {{
    background: linear-gradient(to right, #eef2f3, #ffffff);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}}

.sidebar {{
    position: fixed;
    top: 0;
    left: 0;
    width: 220px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #1a252f);
    overflow-y: auto;
    z-index: 1000;
}}

.sidebar a {{
    color: #ddd;
    display: block;
    padding: 12px 20px;
    text-decoration: none;
}}

.sidebar a:hover {{
    background: rgba(255,255,255,0.1);
    color: #fff;
}}

.main-content {{
    margin-left: 220px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}}

@media (max-width:768px) {{
    .sidebar {{
        left: -220px;
        transition: 0.3s;
    }}
    .sidebar.show {{
        left: 0;
    }}
    .main-content {{
        margin-left: 0;
    }}
}}

.profile-img {{
    width:80px;
    height:80px;
    border-radius:50%;
}}

.profile-card {{
    background:#fff;
    padding:30px;
    border-radius:20px;
    box-shadow:0 8px 25px rgba(0,0,0,0.1);
    margin-top:50px;
}}
</style>

<script>
function toggleSidebar() {{
    document.getElementById("sidebarMenu").classList.toggle("show");
}}

function validatePwd() {{
    let o=document.getElementById("oldPwd").value.trim();
    let n=document.getElementById("newPwd").value.trim();
    let c=document.getElementById("confirmPwd").value.trim();

    if(o==""||n==""||c==""){{alert("All fields required");return false;}}
    if(o==n){{alert("New password must be different");return false;}}
    if(n!=c){{alert("Passwords not match");return false;}}
    return true;
}}
</script>

</head>

<body>

<nav class="navbar navbar-dark bg-dark d-md-none">
<button class="navbar-toggler" onclick="toggleSidebar()">
<span class="navbar-toggler-icon"></span>
</button>
</nav>

<div class="sidebar" id="sidebarMenu">
<div class="text-center py-3 border-bottom">
<img src="images/{spec_img}" class="profile-img mb-2">
<h6 class="text-white">{spec_name}</h6>
</div>

<a href="Specialist_Dashboard.py?specialist_id={Specialist_id}&password={session_password}"><i class="fas fa-home mr-2"></i>Dashboard</a>
<a href="Specialist_Profile.py?specialist_id={Specialist_id}&password={session_password}"><i class="fas fa-user mr-2"></i>Profile</a>
<a href="View_Questions.py?specialist_id={Specialist_id}&password={session_password}"><i class="fas fa-question-circle mr-2"></i>New Questions</a>
<a href="My_Answers.py?specialist_id={Specialist_id}&password={session_password}"><i class="fas fa-check mr-2"></i>My Answers</a>
<a href="Experts_To_Chat.py?specialist_id={Specialist_id}&password={session_password}"><i class="fas fa-comments mr-2"></i>Chat</a>
<a href="Home_Page.py" class="text-danger mt-4"><i class="fas fa-sign-out-alt mr-2"></i>Logout</a>
</div>

<div class="main-content">

<div class="container">
<div class="row justify-content-center">
<div class="col-12 col-sm-10 col-md-8 col-lg-5">
<div class="profile-card text-center">
<img src="images/{spec_img}" class="profile-img mb-3">
<h3>{spec_name}</h3>
<p>{spec_email}</p>
<p>{spec_phone}</p>

<button class="btn btn-primary" data-toggle="modal" data-target="#editProfile">Edit Profile</button>
<button class="btn btn-secondary" data-toggle="modal" data-target="#changePassword">Security</button>
</div>
</div>
</div>
</div>

<!-- EDIT PROFILE MODAL -->
<div class="modal fade" id="editProfile">
<div class="modal-dialog modal-dialog-centered">
<div class="modal-content">
<form method="post" enctype="multipart/form-data">

<div class="modal-header">
<h5 class="modal-title">Update Profile</h5>
<button type="button" class="close" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body">

    <label for="name">Name:</label>
    <input type="text" id="name" name="name" value="{spec_name}" class="form-control mb-2" required>

    <label for="image">Upload Image:</label>
    <input type="file" id="image" name="image" class="form-control">

</div>

<div class="modal-footer">
<input type="submit" name="updateprofile" value="Update" class="btn btn-success btn-block">
</div>

</form>
</div>
</div>
</div>

<!-- CHANGE PASSWORD MODAL -->
<div class="modal fade" id="changePassword">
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
    fetch("Check_Block_Status.py?specialist_id={Specialist_id}&password={session_password}")
    .then(response => response.text())
    .then(data => {{
        data = data.trim().toLowerCase();  // important

        if (data === "blocked") {{
            alert("Your account has been blocked by admin. You are logged out.");
            window.location.href = "Specialist_Login.py";
        }}

        if (data === "password_changed") {{
            alert("Your password has been changed by admin. Please login again.");
            window.location.href = "Specialist_Login.py";
        }}
    }})
    .catch(err => console.log("Error:", err));
}}

// check every 3 seconds
setInterval(checkBlockedStatus, 3000);
</script>

</body>
</html>
""")
