#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
q_id = form.getvalue("q_id")
User_id = form.getvalue("user_id")
like = form.getvalue("like")
answer_id = form.getvalue("answer_id")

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

already_liked = False

if like and answer_id:
    cur.execute("""
        SELECT * FROM answer_likes
        WHERE user_id=%s AND answer_id=%s
    """, (User_id, answer_id))

    exists = cur.fetchone()

    if exists is None:
        cur.execute("""
            INSERT INTO answer_likes (user_id, answer_id)
            VALUES (%s, %s)
        """, (User_id, answer_id))

        cur.execute("""
            UPDATE answers
            SET rating = rating + 1
            WHERE answer_id=%s
        """, (answer_id,))

        con.commit()
    else:
        already_liked = True

cur.execute("SELECT * FROM users WHERE user_id=%s", (User_id,))
user_data = cur.fetchone()

question = None
if q_id:
    cur.execute("""
        SELECT q.question_text, u.name, q.created_at
        FROM questions q
        JOIN users u ON q.user_id = u.user_id
        WHERE q.question_id=%s
    """, (q_id,))
    question = cur.fetchone()

cur.execute("""
SELECT a.answer_id,
       a.answer_text,
       s.name,
       a.rating,
       a.submitted_date
FROM answers a
JOIN specialists s
ON a.specialist_id=s.specialist_id
WHERE a.question_id=%s
""", (q_id,))

answers = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
<title>View Answers</title>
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
.card {
    border-radius: 15px;
    border: none;
    box-shadow: 0 8px 20px rgba(0,0,0,0.08);
}
.answer-box {
    background: #f8f9fa;
    border-left: 4px solid #17a2b8;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 15px;
    transition: 0.3s;
}
.answer-box:hover {
    background: #eef6f8;
    transform: translateY(-2px);
}
.text-success {
    font-weight: 600;
}
.text-primary {
    font-weight: 600;
    font-size: 15px;
}
hr {
    border-top: 1px solid #ddd;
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

<h3 class="text-center mb-4">
    Question & Answers
</h3>
""")

q_timestamp = str(question[2])
q_datetime = datetime.strptime(q_timestamp, "%Y-%m-%d %H:%M:%S")
q_date = q_datetime.strftime("%d-%m-%Y")

print(f"""
<div class="card mb-4 shadow-sm">
<div class="card-body">

<h5 class="text-primary">Question</h5>
<p>{question[0]}</p>

<div class="text-muted small">
<i class="fas fa-user"></i> Asked by: {question[1]} 
<br>
<i class="fas fa-clock"></i> Date: {q_date} 
</div>

<hr>
""")

if answers:
    for ans_id, ans_text, specialist, rating, ans_date in answers:
        timestamp_string = str(ans_date)
        datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
        ans_date = datetime_object.strftime("%d-%m-%Y")

        print(f"""
        <div class="answer-box">
            <h6 class="text-success">
                <i class="fas fa-user-check"></i> Answered by: {specialist}
            </h6>

            <div class="text-muted small mb-2">
                <i class="fas fa-clock"></i> {ans_date}
            </div>

            <p class="mb-2">{ans_text}</p>

            <form method="post">
                <input type="hidden" name="q_id" value="{q_id}">
                <input type="hidden" name="user_id" value="{User_id}">
                <input type="hidden" name="answer_id" value="{ans_id}">

                <div class="d-flex justify-content-end align-items-center">
                    <span class="ml-3 font-weight-bold text-primary">
                    {rating} Likes
                    </span>
                </div>
            </form>
        </div>
""")
        if already_liked and str(ans_id) == str(answer_id):
            print("""
            <div class="text-danger small mt-1">
            You already liked this answer
            </div>
            <hr>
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
