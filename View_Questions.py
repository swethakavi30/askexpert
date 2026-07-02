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
spec_data = cur.fetchone()

spec_name = spec_data[1]
spec_cat_id = spec_data[5]
spec_img = spec_data[4]

cur.execute("""
SELECT 
    q.question_id,
    q.question_text,
    u.name
FROM questions q
JOIN users u ON q.user_id = u.user_id
WHERE q.category_id = %s
AND q.question_id NOT IN (
    SELECT question_id 
    FROM answers 
    WHERE specialist_id = %s
)
ORDER BY q.question_id DESC
""", (spec_cat_id, Specialist_id))

questions = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>View Questions</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet"href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <link rel="stylesheet"href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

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

.sidebar a {
    color: #ccc;
    padding: 12px 20px;
    display: block;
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
.profile-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #fff;
    box-shadow: 0 0 10px rgba(0,0,0,0.2);
}
h3 {
    font-weight: 600;
    color: #343a40;
}
.question-card {
    margin-bottom: 20px;
    border: none;
    border-radius: 15px;
    transition: 0.3s;
}
.question-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}
.card-text {
    font-size: 14px;
    color: #555;
}
.text-muted {
    font-size: 13px;
}
.btn-success {
    border-radius: 20px;
    padding: 6px 15px;
    background: linear-gradient(45deg, #28a745, #1e7e34);
    border: none;
}
.btn-success:hover {
    background: linear-gradient(45deg, #1e7e34, #145c25);
    transform: scale(1.05);
}
* {
    transition: all 0.2s ease-in-out;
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
    <button class="navbar-toggler" type="button" onclick="toggleSidebar()">
        <span class="navbar-toggler-icon"></span>
    </button>
</nav>

<div class="sidebar" id="sidebarMenu">
    <div class="text-center py-3 border-bottom">
        <img src="images/{spec_img}" class="profile-img mb-2">
        <h6 class="text-white mb-0">{spec_name}</h6>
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
<div class="container mt-4">
<h3 class="mb-4 text-center text-dark">User Questions</h3>
<div class="row">
""")

for q in questions:
    question_id = q[0]
    question_text = q[1]
    name = q[2]

    print(f"""
        <div class="col-md-6">
            <div class="card question-card shadow-sm">
                <div class="card-body">

                    <h6 class="text-muted">
                    Asked by: {name}
                    </h6>

                    <p class="card-text">
                    {question_text}
                    </p>

                    <a href="Answer_Questions.py?question_id={question_id}&specialist_id={Specialist_id}&password={session_password}"
                    class="btn btn-success btn-sm">
                    Answer Now
                    </a>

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
