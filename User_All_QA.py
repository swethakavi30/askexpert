#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")
like_answer_id = form.getvalue("like_answer_id")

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

if like_answer_id and User_id:
    cur.execute("""
        SELECT rating_id FROM ratings
        WHERE user_id=%s AND answer_id=%s
    """, (User_id, like_answer_id))
    liked = cur.fetchone()

    if liked:
        cur.execute("""
            DELETE FROM ratings
            WHERE user_id=%s AND answer_id=%s
        """, (User_id, like_answer_id))
        cur.execute("""
            UPDATE answers
            SET rating = GREATEST(rating-1,0)
            WHERE answer_id=%s
        """, (like_answer_id,))
    else:
        cur.execute("""
            INSERT INTO ratings(user_id, answer_id)
            VALUES(%s,%s)
        """, (User_id, like_answer_id))
        cur.execute("""
            UPDATE answers
            SET rating = rating+1
            WHERE answer_id=%s
        """, (like_answer_id,))
    con.commit()

cur.execute("SELECT * FROM users WHERE user_id=%s", (User_id,))
user_data = cur.fetchone()

keyword = form.getvalue("keyword") or ""
category_id = form.getvalue("category") or ""
year = form.getvalue("year") or ""

query = """
    SELECT q.question_id, q.question_text, q.created_at, u.name, c.category_name
    FROM questions q
    LEFT JOIN users u ON q.user_id = u.user_id
    LEFT JOIN categories c ON q.category_id = c.category_id
    WHERE 1=1
"""
params = []

if keyword:
    query += " AND q.question_text LIKE %s"
    params.append(f"%{keyword}%")
if category_id:
    query += " AND q.category_id=%s"
    params.append(category_id)
if year:
    query += " AND YEAR(q.created_at)=%s"
    params.append(year)

query += " ORDER BY q.created_at DESC"

cur.execute(query, tuple(params))
all_questions = cur.fetchall()

cur.execute("SELECT category_id, category_name FROM categories ")
categories = cur.fetchall()

cur.execute("SELECT DISTINCT YEAR(created_at) FROM questions ORDER BY YEAR(created_at) DESC")
years = cur.fetchall()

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
<title>User Dashboard - All Q&A</title>

<style>
body {
    background: linear-gradient(to right, #eef2f3, #ffffff);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}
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
.main-content {
    margin-left: 240px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}
@media (max-width:768px){
    .sidebar { left: -240px; transition: 0.3s; }
    .sidebar.active { left: 0; }
    .main-content { margin-left: 0; }
}
.sidebar a {
    color: #ddd;
    display: block;
    padding: 12px 20px;
    text-decoration: none;
}
.sidebar a:hover {
    background: rgba(255,255,255,0.1);
    color: #fff;
}
.user-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    border: 3px solid #fff;
}
.card-question {
    border-radius: 12px;
}
.answer-box {
    background: #f8f9fa;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>

<script>
function toggleSidebar(){
    document.getElementById("sidebar").classList.toggle("active");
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

<h3 class="mb-4 text-center">All Questions & Answers</h3>

<form method="get" class="form-inline mb-3">
<input type="hidden" name="user_id" value="{User_id}">
<input type="text" name="keyword" class="form-control mr-2 mb-2" placeholder="Keyword" value="{keyword}">
<select name="category" class="form-control mr-2 mb-2">
<option value="">All Categories</option>
""")

for c_id, c_name in categories:
    selected = "selected" if str(c_id) == str(category_id) else ""
    print(f'<option value="{c_id}" {selected}>{c_name}</option>')

print("""
</select>

<select name="year" class="form-control mr-2 mb-2">
<option value="">All Years</option>
""")

for (y,) in years:
    selected = "selected" if str(y) == str(year) else ""
    print(f'<option value="{y}" {selected}>{y}</option>')

print("""
</select>
<button type="submit" class="btn btn-primary mb-2">Search</button>
</form>

<div class="accordion" id="qaAccordion">
""")

accordion_id = 1
for q in all_questions:
    q_id, q_text, q_time, q_user_name, q_category = q
    q_time_fmt = q_time.strftime("%d-%m-%Y")

    print(f"""
<div class="card card-question mb-2">
<div class="card-header">
<button class="btn btn-link text-dark" data-toggle="collapse" data-target="#c{accordion_id}">
{q_text[:80]}...
<br><small class="text-muted">{q_user_name} | {q_category} | {q_time_fmt}</small>
</button>
</div>

<div id="c{accordion_id}" class="collapse">
<div class="card-body">
""")

    cur.execute("""
        SELECT a.answer_id, a.answer_text, a.rating, a.submitted_date, s.name, a.specialist_id
        FROM answers a
        LEFT JOIN specialists s ON a.specialist_id = s.specialist_id
        WHERE a.question_id=%s
    """, (q_id,))
    answers = cur.fetchall()

    for a_id, a_text, rating, a_time, s_name, sp_id in answers:

        cur.execute("""
            SELECT rating_id FROM ratings
            WHERE user_id=%s AND answer_id=%s
        """, (User_id, a_id))
        liked_check = cur.fetchone()

        print(f"""
<div class="answer-box">
{a_text}<br>
<small class="text-muted">{s_name} | Likes {rating}</small>
<br>
""")

        if liked_check:
            print(f'<a href="User_All_QA.py?user_id={User_id}&like_answer_id={a_id}" class="btn btn-sm btn-danger">Liked</a>')
        else:
            print(f'<a href="User_All_QA.py?user_id={User_id}&like_answer_id={a_id}" class="btn btn-sm btn-success">Like</a>')

        print("</div>")

    print("""
</div></div></div>
""")
    accordion_id += 1

print(f"""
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
