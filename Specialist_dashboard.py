#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
Specialist_id = form.getvalue("specialist_id")
answer_id = form.getvalue("answer_id")
session_password = form.getvalue("password")

if not Specialist_id:
    print("""
    <script>
    alert("Session expired. Please login again.");
    window.location.href="Specialist_Login.py";
    </script>
    """)
    exit()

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
spec_cat = spec_data[5]
spec_img = spec_data[4]

cur.execute("SELECT COUNT(*) FROM answers WHERE specialist_id=%s", (Specialist_id,))
ans_given = cur.fetchone()[0]

cur.execute("""SELECT COUNT(*) FROM questions q WHERE q.category_id=%s AND q.question_id NOT IN 
    (SELECT question_id FROM answers WHERE specialist_id=%s ) """, (spec_cat, Specialist_id))
pending_questions = cur.fetchone()[0]

cur.execute("""
SELECT q.question_id, q.question_text, q.created_at, 
       a.answer_text, a.submitted_date, a.rating
FROM questions q
JOIN answers a ON q.question_id = a.question_id
WHERE a.specialist_id = %s
ORDER BY a.rating DESC
LIMIT 5
""", (Specialist_id,))

records = cur.fetchall()

if answer_id != None:
    cur.execute("""
    UPDATE answers 
    SET rating = rating + 1 
    WHERE answer_id = %s
    """, (answer_id,))
    con.commit()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Specialist Dashboard</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
</head>

<style>
body {
    background: linear-gradient(135deg, #eef2f7, #f8f9fa);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.sidebar {
    background: linear-gradient(180deg, #2c3e50, #343a40);
    position: fixed;
    top: 0;
    left: 0;
    width: 230px;
    height: 100%;
    z-index: 1000;
    overflow-y: auto;
    box-shadow: 2px 0 10px rgba(0,0,0,0.15);
}

.sidebar a {
    color:white;
    padding:12px;
    display:block;
    text-decoration:none;
    margin:4px 8px;
    border-radius:6px;
    transition:0.3s;
}

.sidebar a:hover {
    background:#495057;
    padding-left:18px;
}

main {
    margin-left: 230px;
    height: 100vh;
    overflow-y: auto;
}

@media (max-width: 768px) {
    .sidebar {
        left: -230px;
        transition: 0.3s;
    }

    .sidebar.active {
        left: 0;
    }

    main {
        margin-left: 0;
    }
}

.user-img {
    width:70px;
    height:70px;
    border-radius:50%;
    object-fit:cover;
    border:3px solid #fff;
    box-shadow:0 0 10px rgba(0,0,0,0.2);
}

.card {
    border:none;
    border-radius:12px;
    transition:0.3s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow:0 6px 20px rgba(0,0,0,0.15);
}

.bg-primary {
    background: linear-gradient(135deg, #4e73df, #224abe) !important;
    color:white !important;
}

.bg-success {
    background: linear-gradient(135deg, #1cc88a, #13855c) !important;
    color:white !important;
}

.qa-box {
    background:white;
    border-radius:12px;
    padding:18px;
    margin-bottom:15px;
    box-shadow:0 4px 10px rgba(0,0,0,0.08);
}

.answer-box {
    background: linear-gradient(135deg, #f1f3f5, #e9ecef);
    border-radius:10px;
    padding:12px;
    margin-top:10px;
}

.card-header {
    font-weight:600;
}

.btn-primary {
    border-radius:8px;
}

.badge-warning {
    font-size:14px;
    padding:8px 12px;
    border-radius:8px;
}

h3 {
    font-weight:600;
}

.highest-card {
    border-radius: 18px;
    background: linear-gradient(135deg, #ffffff, #f8f9ff);
    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.highest-card .card-header {
    background: linear-gradient(135deg, #4e73df, #224abe);
    color: white;
}

.title-text {
    font-size: 17px;
}
</style>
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
        <img src="images/{spec_img}" class="user-img mb-2">
        <h6 class="text-white">{spec_name}</h6>
        <small class="text-light">Expert</small>
    </div>

    <a href="Specialist_Dashboard.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-home mr-2"></i> Dashboard
    </a>
    <a href="Specialist_Profile.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-user mr-2"></i> Profile
    </a>
    <a href="View_Questions.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-question-circle mr-2"></i>New Questions
    </a>
    <a href="My_Answers.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-check mr-2"></i> My Answers
    </a>
    <a href="Experts_To_Chat.py?specialist_id={Specialist_id}&password={session_password}">
        <i class="fas fa-comments mr-2"></i> Chat
    </a>
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<main class="p-4">

<div class="d-flex justify-content-between mb-4">
    <h3>Specialist Dashboard</h3>
    <a href="View_Questions.py?specialist_id={Specialist_id}" class="btn btn-primary">Answer Questions</a>
</div>

<div class="row">
    <div class="col-md-6 mb-4">
        <a href="My_Answers.py?specialist_id={Specialist_id}" style="text-decoration:none;">
            <div class="card text-center bg-success">
                <div class="card-body">
                    <h4>{ans_given}</h4>
                    Answers Given
                </div>
            </div>
        </a>
    </div>

    <div class="col-md-6 mb-4">  
        <a href="View_Questions.py?specialist_id={Specialist_id}" style="text-decoration:none;">
            <div class="card text-center bg-primary">
                <div class="card-body">
                    <h4>{pending_questions}</h4>
                    Pending Questions
                </div>
            </div>
        </a>
    </div>
</div>

<div class="card highest-card mb-4">
<div class="card-header">
    Top Rated Answers
</div>
<div class="card-body">
""")

for r in records:
    qid, q_text, q_time, ans_text, ans_time, rating = r

    formatted_time = q_time.strftime("%d-%m-%Y")
    format_time = ans_time.strftime("%d-%m-%Y")

    print(f"""
    <div class="qa-box">
        <div class="row">
            <div class="col-md-8"><strong>Question:</strong><br>{q_text}</div>
            <div class="col-md-4 text-right text-muted">Asked on : {formatted_time}</div>
        </div>

        <div class="answer-box">
            <div class="row">
                <div class="col-md-8">
                    <strong>Answer:</strong><br>{ans_text}
                    <br><small class="text-muted">Answered By: {spec_name} - ({format_time})</small>
                </div>
                <div class="col-md-4 text-right">
                    <span class="badge badge-warning p-2">
                        <i class="fas fa-star"></i> {rating}
                    </span>
                </div>
            </div>
        </div>
    </div>
    """)

print(f"""
</div>
</div>

</main>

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
