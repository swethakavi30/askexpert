#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

question_id = form.getvalue("question_id")
if isinstance(question_id, list):
    question_id = question_id[0]

Specialist_id = form.getvalue("specialist_id")
if isinstance(Specialist_id, list):
    Specialist_id = Specialist_id[0]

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

answer_text = form.getvalue("answer")

cur.execute("SELECT * FROM specialists WHERE specialist_id=%s", (Specialist_id,))
spec_data = cur.fetchone()

spec_name = spec_data[1]
spec_cat = spec_data[5]
spec_img = spec_data[4]

cur.execute("""
SELECT question_text, created_at, category_id
FROM questions
WHERE question_id=%s
""", (question_id,))

q = cur.fetchone()

question_text = q[0]
date = q[1]
question_cat = q[2]

formatted_time = date.strftime("%d-%m-%Y")

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Answer Questions</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<style>
body {
    background: linear-gradient(135deg, #eef2f7, #f8f9fa);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}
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
.profile-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #fff;
}
.card {
    margin-top: 40px;
    border-radius: 15px;
}
textarea {
    resize: none;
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
<div class="container">
    <div class="card shadow">
        <div class="card-header bg-primary text-white">
            <h4>Answer Question</h4>
        </div>

        <div class="card-body">
            <h5 class="text-dark">Question</h5>
            <p class="text-muted">{formatted_time}</p>

            <div class="alert alert-secondary">
            {question_text}
            </div>

        <form method="post" enctype="multipart/form-data"> 
            <input type="hidden" name="question_id" value="{question_id}">
            <input type="hidden" name="specialist_id" value="{Specialist_id}">
            <input type="hidden" name="password" value="{session_password}">
            <label>Your Answer</label>
            <textarea name="answer" class="form-control mb-3" rows="6" required></textarea>
            <input type="submit" name="submit" value="Submit Answer" class="btn btn-success">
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

Submit = form.getvalue("submit")

if Submit != None:
    if question_cat == spec_cat:
        cur.execute("""
        INSERT INTO answers(question_id, specialist_id, answer_text)
        VALUES (%s,%s,%s)
        """, (question_id, Specialist_id, answer_text))
        con.commit()

        print(f"""
        <script>
            alert("Answer submitted successfully!");
            window.location.href="My_Answers.py?specialist_id={Specialist_id}&password={session_password}";
        </script>
        """)
