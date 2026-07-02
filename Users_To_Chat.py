#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")
Specialist_id = form.getvalue("specialist_id")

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

cur.execute("SELECT * FROM users WHERE user_id=%s", (User_id,))
user_data = cur.fetchone()

cur.execute("""
SELECT specialist_id,name,category_id,profile_image
FROM specialists
WHERE status='approved'
""")
specialists = cur.fetchall()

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
    <title>Users To Chat</title>

    <style>
    body {
        background: linear-gradient(135deg, #eef2f7, #f8f9fa);
        font-family: 'Segoe UI', sans-serif;
        overflow: hidden;
    }

    /* FIXED SIDEBAR */
    .sidebar {
        position: fixed;
        top: 0;
        left: 0;
        width: 250px;
        height: 100vh;
        background: linear-gradient(180deg, #2c3e50, #1a252f);
        box-shadow: 2px 0 15px rgba(0,0,0,0.1);
        overflow-y: auto;
        z-index: 1000;
    }

    .sidebar a {
        color: #ccc;
        display: block;
        padding: 12px 20px;
        text-decoration: none;
        border-radius: 8px;
        margin: 5px 10px;
        transition: 0.3s;
    }

    .sidebar a:hover {
        background: rgba(255,255,255,0.1);
        color: #fff;
        transform: translateX(5px);
    }

    .sidebar a.active {
        background: #007bff;
        color: #fff;
    }

    .sidebar a:focus {
        outline: none;
        box-shadow: none;
    }

    .user-img {
        width: 70px;
        height: 70px;
        border-radius: 50%;
        border: 3px solid #fff;
        box-shadow: 0 0 10px rgba(0,0,0,0.2);
    }

    /* MAIN CONTENT SCROLL */
    .main-content {
        margin-left: 250px;
        height: 100vh;
        overflow-y: auto;
        padding: 20px;
    }

    /* RESPONSIVE */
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
        document.querySelector('.sidebar').classList.toggle('active');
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

<div class="sidebar">
    <div class="text-center py-3 border-bottom">
        <img src="images/{user_data[13]}" class="user-img mb-2">
        <h6 class="text-white">{user_data[1]}</h6>
    </div>

    <a href="User_Dashboard.py?user_id={User_id}">
        <i class="fas fa-home mr-2"></i>Dashboard
    </a>
    <a href="User_All_QA.py?user_id={User_id}">
        <i class="fas fa-database mr-2"></i>Q&A Records
    </a>
    <a href="User_Profile.py?user_id={User_id}">
        <i class="fas fa-user mr-2"></i>Profile
    </a>
    <a href="User_Ask_Questions.py?user_id={User_id}">
        <i class="fas fa-pen mr-2"></i>Ask Question
    </a>
    <a href="User_My_Questions.py?user_id={User_id}">
        <i class="fas fa-list mr-2"></i>My Q&A
    </a>
    <a href="Users_To_Chat.py?user_id={User_id}">
        <i class="fas fa-comments mr-2"></i>Chat
    </a>
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<div class="main-content">
<div class="container mt-3">
<h4 class="text-center">Available Specialists</h4>
<div class="row">
""")

for Specialist_id, name, category_id, Profile_image in specialists:
    cur.execute(
        "SELECT category_name FROM categories WHERE category_id=%s",
        (category_id,)
    )
    cat = cur.fetchone()
    category_name = cat[0]

    print(f"""
    <div class="col-12 mb-3">
        <div class="card shadow-sm">
            <div class="card-body">
                <div class="d-flex align-items-center">

                    <img src="images/{Profile_image}"
                         width="70" height="70"
                         class="rounded-circle mr-3">

                    <div class="flex-grow-1">
                        <h5 class="mb-1">{name}</h5>
                        <p class="text-muted mb-0">{category_name}</p>
                    </div>

                    <a href="User_Chat_Box.py?user_id={User_id}&specialist_id={Specialist_id}"
                       class="btn btn-primary btn-sm">
                       Chat Now
                    </a>

                </div>
            </div>
        </div>
    </div>
""")

print(f"""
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
