#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")

cur.execute("SELECT status FROM users WHERE user_id=%s", (User_id,))
res = cur.fetchone()

if res and res[0].lower() == "blocked":
    print("""
    <script>
    alert('Account blocked by Admin. Logging out...');
    window.location='User_Login.py';
    </script>
    """)
    import sys
    sys.exit()

q = """SELECT * FROM users WHERE user_id='%s' """ % (User_id)
cur.execute(q)
user_data = cur.fetchone()

print("""
<!DOCTYPE html>
<html>
<head>
<title>My Questions</title>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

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
    width: 250px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #1a252f);
    box-shadow: 2px 0 10px rgba(0,0,0,0.1);
    overflow-y: auto;
    z-index: 1000;
}

.sidebar a {
    color: #ddd;
    display: block;
    padding: 12px 20px;
    text-decoration: none;
    transition: 0.3s;
}

.sidebar a:hover,
.sidebar a.active {
    background: rgba(255,255,255,0.1);
    color: #fff;
    border-radius: 8px;
}

.user-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    border: 3px solid #fff;
}

/* MAIN CONTENT SCROLL */
.main-content {
    margin-left: 250px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}

/* MOBILE */
@media (max-width:768px){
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
    .menu-btn {
        position: fixed;
        top: 15px;
        left: 15px;
        z-index: 1100;
    }
}

h3 {
    font-weight: 600;
    color: #2c3e50;
}

.question-card {
    border: none;
    border-radius: 15px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
    height: 100%;
    transition: 0.3s;
}

.question-card:hover {
    transform: translateY(-5px);
}

.text-primary {
    font-weight: 600;
}

.btn-success {
    border-radius: 25px;
    background: linear-gradient(45deg, #28a745, #5cd65c);
    border: none;
}

.container {
    max-width: 1100px;
}
</style>

<script>
function toggleMenu(){
    document.querySelector(".sidebar").classList.toggle("active");
}
</script>

</head>
""")

print(f"""
<body>

<button class="btn btn-dark d-md-none menu-btn" onclick="toggleMenu()">
<i class="fas fa-bars"></i>
</button>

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
<h3 class="mb-2 text-center">My Questions</h3>
<div class="row">
""")

query = """
SELECT q.question_id, q.question_text, c.category_name, q.created_at
FROM questions q
JOIN categories c ON q.category_id = c.category_id
WHERE q.user_id = %s
ORDER BY q.question_id DESC
"""
cur.execute(query, (User_id,))
rows = cur.fetchall()

for q_id, question, category_name, created_at in rows:
    formatted_date = created_at.strftime("%d %b %Y")
    print(f"""
    <div class="col-md-12 col-sm-6 mb-4">
        <div class="card question-card">
            <div class="card-body d-flex flex-column">
                <h6 class="text-primary">Category: {category_name}</h6>
                <p class="text-muted">
                    <i class="far fa-calendar-alt"></i> {formatted_date}
                </p>
                <p class="card-text flex-grow-1"><b>Question:</b> {question}</p>

                <form method="post" enctype="multipart/form-data">
                    <input type="hidden" name="q_id" value="{q_id}">
                    <input type="hidden" name="user_id" value="{User_id}">
                    <a href="User_View_Answer.py?q_id={q_id}&user_id={User_id}" 
                       class="btn btn-sm btn-success">
                       View Answer
                    </a>
                </form>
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

setInterval(checkBlockedStatus, 2000);
</script>

</body>
</html>
""")
