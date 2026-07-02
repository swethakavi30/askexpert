#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

cur.execute("SELECT COUNT(*) FROM answers")
questions_answered = cur.fetchone()[0]

cur.execute("SELECT MAX(rating) FROM answers")
result = cur.fetchone()
top_rating = result[0]

cur.execute("SELECT COUNT(*) FROM users")
total_users = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM specialists")
total_specialists = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM questions")
total_questions = cur.fetchone()[0]

cur.execute("""
SELECT question_id, question_text, created_at
FROM questions
WHERE DATE(created_at) = CURDATE()
ORDER BY created_at DESC
LIMIT 6
""")
recent_questions = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Admin Dashboard</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<style>
body{
background:linear-gradient(135deg,#eef2f7,#f8f9fa);
font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;
}

/* ===== FIXED SIDEBAR ONLY CHANGE ===== */
.sidebar{
position:fixed;
top:0;
left:0;
width:250px;
height:100vh;
overflow-y:auto;
background:linear-gradient(180deg,#2c3e50,#343a40);
box-shadow:2px 0 10px rgba(0,0,0,0.1);
z-index:1000;
}

.sidebar a{
color:#fff;
display:block;
padding:12px;
text-decoration:none;
transition:0.3s;
border-radius:5px;
margin:3px 8px;
}

.sidebar a:hover{
background:#495057;
padding-left:18px;
}

/* MAIN CONTENT SCROLL */
main{
margin-left:250px;
height:100vh;
overflow-y:auto;
}

/* RESPONSIVE */
@media (max-width:768px){
.sidebar{
left:-250px;
transition:0.3s;
}
.sidebar.show{
left:0;
}
main{
margin-left:0;
}
}

/* ===== YOUR ORIGINAL STYLES (UNCHANGED) ===== */

.card{
border:none;
border-radius:12px;
transition:0.3s;
}

.card:hover{
transform:translateY(-5px);
box-shadow:0 6px 20px rgba(0,0,0,0.15);
}

.card.bg-primary{
background:linear-gradient(135deg,#4e73df,#224abe)!important;
color:#fff!important;
}

.card.bg-success{
background:linear-gradient(135deg,#1cc88a,#13855c)!important;
color:#fff!important;
}

.card.bg-info{
background:linear-gradient(135deg,#36b9cc,#258391)!important;
color:#fff!important;
}

h3{
font-weight:600;
color:#333;
}

.btn-link{
color:#333;
text-decoration:none;
}

.btn-link:hover{
text-decoration:none;
color:#007bff;
}

.border.rounded{
border-radius:10px!important;
background:#fdfdfd;
transition:0.2s;
}

.border.rounded:hover{
background:#f1f5ff;
}

.badge-success{
font-size:14px;
padding:6px 10px;
}

.card-header{
font-weight:600;
letter-spacing:0.5px;
}

.collapse{
transition:all 0.3s ease;
}
</style>
</head>
""")

print(f"""
<body>

<!-- MOBILE NAVBAR -->
<nav class="navbar navbar-dark bg-dark d-md-none">
<button class="navbar-toggler" onclick="toggleSidebar()">
<span class="navbar-toggler-icon"></span>
</button>
</nav>

<div class="sidebar" id="sidebarMenu">

<div class="text-center text-white">
<div class="mx-auto mb-2 mt-4 d-flex align-items-center justify-content-center rounded-circle"
style="width:60px;height:60px;border:2px solid #fff;">
<i class="fas fa-user-shield fa-lg"></i>
</div>

<h5 class="py-3 border-bottom">Admin Panel</h5>
</div>

<a href="Admin_Dashboard.py"><i class="fas fa-home mr-2"></i>Dashboard</a>

<a data-toggle="collapse" href="#specialistMenu">
<i class="fas fa-user-tie mr-2"></i>Manage Expert
</a>

<div id="specialistMenu" class="collapse pl-3">
<a href="Manage_Specialists.py">All</a>
<a href="Approved_Specialists.py">Approved</a>
<a href="Rejected_Specialists.py">Rejected</a>
</div>

<a data-toggle="collapse" href="#userMenu">
<i class="fas fa-users mr-2"></i>Manage Users
</a>

<div id="userMenu" class="collapse pl-3">
<a href="View_Users.py">All</a>
<a href="Blocked_Users.py">Blocked</a>
</div>

<a href="All_QA.py">
<i class="fas fa-database mr-2"></i>Q&A Records
</a>

<a href="Likes.py">
<i class="fas fa-star mr-2"></i>Likes
</a>

<a href="Home_Page.py" class="text-danger mt-4">
<i class="fas fa-sign-out-alt mr-2"></i>Logout
</a>

</div>

<main class="p-4">

<h3 class="mb-4">Admin Dashboard</h3>

<div class="row">

<div class="col-md-4 mb-3">
<a href="All_QA.py" style="text-decoration:none;">
<div class="card bg-primary text-dark text-center shadow">
<div class="card-body">
<h4>{questions_answered}</h4>
Questions Answered
</div>
</div>
</a>
</div>

<div class="col-md-4 mb-3">
<a href="Likes.py" style="text-decoration:none;">
<div class="card bg-info text-dark text-center shadow">
<div class="card-body">
<h4>{top_rating}</h4>
Highest Rating
</div>
</div>
</a>
</div>

<div class="col-md-4 mb-3">
<a href="All_QA.py" style="text-decoration:none;">
<div class="card bg-success text-dark text-center shadow">
<div class="card-body">
<h4>{total_questions}</h4>
Total Questions
</div>
</div>
</a>
</div>

</div>

<div class="row">
<div class="col-md-6 mb-3">
<a href="Approved_Specialists.py" style="text-decoration:none;">
<div class="card bg-success text-dark text-center shadow">
<div class="card-body">
<h4>{total_specialists}</h4>
Total Specialists
</div>
</div>
</a>
</div>

<div class="col-md-6 mb-3">
<a href="View_Users.py" style="text-decoration:none;">
<div class="card bg-primary text-dark text-center shadow">
<div class="card-body">
<h4>{total_users}</h4>
Total Users
</div>
</div>
</a>
</div>
</div>
""")

print("""
<div class="card mt-3">
<div class="card-header bg-dark text-white">
Recent Questions and Answers
</div>
<div class="card-body">
<div class="row" id="qaAccordion">
""")

all_id = 1
for q in recent_questions:
    q_id = q[0]
    q_text = q[1]
    q_time = q[2]

    timestamp_string = str(q_time)
    dt = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
    q_time_str = dt.strftime("%d-%m-%Y")

    print(f"""
<div class="col-md-12 mb-3">
<div class="card h-100 border">
<div class="card-header p-2 bg-light">
<button class="btn btn-link text-left w-100"
data-toggle="collapse"
data-target="#collapse{all_id}">

{q_text[:80]}
<br>
<small class="text-muted">{q_time_str}</small>

</button>
</div>

<div id="collapse{all_id}" class="collapse" data-parent="#qaAccordion">
<div class="card-body bg-white">
""")

    cur.execute("""
SELECT answer_text, rating, submitted_date, specialist_id
FROM answers
WHERE question_id=%s
ORDER BY submitted_date DESC
""", (q_id,))

    answers = cur.fetchall()

    if answers:
        for ans in answers:
            a_text = ans[0]
            rating = ans[1]
            a_time = ans[2]
            specialist_id = ans[3]

            cur.execute("SELECT name FROM specialists WHERE specialist_id=%s", (specialist_id,))
            spec = cur.fetchone()
            specialist = spec[0] if spec else "Unknown"

            timestamp_string = str(a_time)
            dt = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
            a_time_str = dt.strftime("%d-%m-%Y")

            print(f"""
<div class="border rounded p-2 mb-2 bg-light">
<strong>Answer:</strong> {a_text}<br>
<strong>Specialist:</strong> {specialist}<br>
<strong>Rating:</strong>
<span class="badge badge-success">{rating}</span><br>
<small>{a_time_str}</small>
</div>
""")
    else:
        print("<div class='alert alert-warning'>No answers yet.</div>")

    print("""
</div>
</div>
</div>
</div>
""")

    all_id += 1

print("""
</div>
</div>
</div>

</main>

<script>
function toggleSidebar(){
document.getElementById("sidebarMenu").classList.toggle("show");
}
</script>

</body>
</html>
""")
