#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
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

cur.execute("SELECT * FROM specialists WHERE specialist_id=%s", (Specialist_id,))
spec = cur.fetchone()

cur.execute("""SELECT user_id, name, profile_image FROM users WHERE user_id IN 
(SELECT user_id FROM chat WHERE specialist_id = %s)""", (Specialist_id,))
users = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Experts To Chat</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<style>
body {
    background: linear-gradient(135deg, #eef2f7, #f8f9fa);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    overflow: hidden;
}
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 250px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #343a40);
    box-shadow: 2px 0 10px rgba(0,0,0,0.15);
    overflow-y: auto;
    z-index: 1000;
}
.main-content {
    margin-left: 250px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}
@media (max-width: 768px) {
    .sidebar {
        left: -250px;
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
    color:white;
    padding:12px;
    display:block;
    text-decoration:none;
    margin:4px 8px;
    border-radius:6px;
}
.sidebar a:hover {
    background:#495057;
    padding-left:18px;
}
.profile-img {
    width:70px;
    height:70px;
    border-radius:50%;
    object-fit:cover;
    border:3px solid #fff;
}
.card {
    border: none;
    border-radius: 15px;
    transition: 0.3s;
}
.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}
.card img {
    border: 2px solid #dee2e6;
}
.btn-primary {
    background: linear-gradient(45deg, #007bff, #0056b3);
    border: none;
    border-radius: 20px;
    padding: 6px 15px;
    transition: 0.3s;
}
.btn-primary:hover {
    background: linear-gradient(45deg, #0056b3, #003f7f);
    transform: scale(1.05);
}
h4 {
    font-weight: 600;
    margin-bottom: 20px;
    color: #343a40;
}
</style>

<script>
function toggleSidebar() {
    document.getElementById("sidebarMenu").classList.toggle("active");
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

<div class="sidebar" id="sidebarMenu">
    <div class="text-center py-3 border-bottom">
        <img src="images/{spec[4]}" class="profile-img mb-2">
        <h6 class="text-white mb-0">{spec[1]}</h6>
        <small class="text-light">Expert</small>
    </div>

    <a href="Specialist_Dashboard.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-home mr-2"></i>Dashboard
    </a>
    <a href="Specialist_Profile.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-user mr-2"></i>Profile
    </a>
    <a href="View_Questions.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-question-circle mr-2"></i>New Questions
    </a>
    <a href="My_Answers.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-check mr-2"></i>My Answers
    </a>
    <a href="Experts_To_Chat.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-comments mr-2"></i>Chat
    </a>
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<div class="main-content">
<div class="container mt-3">
<h4 class="text-center">Users Available for Chat</h4>
<div class="row">
""")

for User_id, name, Profile_image in users:
    print(f"""
<div class="col-12 mb-3">
    <div class="card shadow-sm">
        <div class="card-body">
            <div class="d-flex align-items-center">
                <img src="images/{Profile_image}" width="70" height="70" class="rounded-circle mr-3">
                <div class="flex-grow-1">
                    <h5 class="mb-1">{name}</h5>
                    <p class="text-muted mb-0">User</p>
                </div>
                <a href="Specialist_Chat_Box.py?specialist_id={Specialist_id}&user_id={User_id}&password={session_password}" class="btn btn-primary btn-sm">Chat Now</a>
            </div>
        </div>
    </div>
</div>
""")

print(f"""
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
