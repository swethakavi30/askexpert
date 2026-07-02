#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")
Search = form.getvalue("search")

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

results = {}

if Search is not None:
    keyword = "%" + Search + "%"

    sql = """
        SELECT q.question_id,
               q.question_text,
               q.created_at,
               a.answer_text,
               a.submitted_date
        FROM questions q
        LEFT JOIN answers a
            ON q.question_id = a.question_id
        WHERE q.user_id=%s
        AND q.question_text LIKE %s
    """

    cur.execute(sql, (User_id, keyword))
    rows = cur.fetchall()

    for row in rows:
        qid = row[0]

        created_date = ""
        if row[2]:
            created_date = row[2].strftime("%d-%b-%Y %I:%M %p")

        if qid not in results:
            results[qid] = {
                "question": row[1],
                "created": created_date,
                "answers": []
            }

        if row[3] is not None:
            ans_date = ""
            if row[4]:
                ans_date = row[4].strftime("%d-%b-%Y %I:%M %p")

            results[qid]["answers"].append((row[3], ans_date))

print("""
<!DOCTYPE html>
<html>
<head>
    <title>Search Results</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
    <style>
    body {
        margin: 0;
        overflow: hidden;
        background: linear-gradient(135deg, #eef2f7, #f8f9fa);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

/* FIXED SIDEBAR */
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 230px;
    height: 100vh;
    z-index: 1000;
    overflow-y: auto;
    background: linear-gradient(180deg, #2c3e50, #343a40);
    box-shadow: 2px 0 10px rgba(0,0,0,0.15);
}

.sidebar a {
    color:#ddd;
    display:block;
    padding:12px 20px;
    text-decoration:none;
    margin:4px 10px;
    border-radius:6px;
    transition:0.3s;
}

.sidebar a:hover {
    background:#495057;
    color:#fff;
    padding-left:25px;
}

/* MAIN CONTENT SCROLL */
.main-content {
    margin-left: 230px;
    height: 100vh;
    overflow-y: auto;
}

/* MOBILE (FIXED) */
@media (max-width: 768px) {
    body {
        overflow: auto;
    }

    .sidebar {
        left: -230px;
        transition: left 0.3s ease;
        position: fixed;
        z-index: 2000;
    }

    .sidebar.active {
        left: 0;
    }

    .main-content {
        margin-left: 0;
        height: auto;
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
    </style>
</head>
""")

print(f"""
<body>
<nav class="navbar navbar-dark bg-dark d-md-none">
    <button class="navbar-toggler" data-toggle="collapse" data-target="#sidebar">
    <span class="navbar-toggler-icon"></span>
    </button>
</nav>

<div class="container-fluid">
    <div class="row">
        <div class="col-md-3 col-lg-2 sidebar collapse d-md-block" id="sidebar">
            <div class="text-center py-3 border-bottom">
            <img src="images/{user_data[13]}" class="user-img mb-2">
            <h6 class="text-white">{user_data[1]}</h6>
            </div>

            <a href="User_Dashboard.py?user_id={User_id}">
            <i class="fas fa-home mr-2"></i> Dashboard
            </a>

            <a href="User_All_QA.py?user_id={User_id}">
            <i class="fas fa-database mr-2"></i>Q&A Records
            </a>

            <a href="User_Profile.py?user_id={User_id}">
            <i class="fas fa-user mr-2"></i> Profile
            </a>

            <a href="User_Ask_Questions.py?user_id={User_id}">
            <i class="fas fa-pen mr-2"></i> Ask Question
            </a>

            <a href="User_My_Questions.py?user_id={User_id}">
            <i class="fas fa-list mr-2"></i> My Q&A
            </a>

            <a href="Users_To_Chat.py?user_id={User_id}">
            <i class="fas fa-comments mr-2"></i> Chat
            </a>

            <a href="Home_Page.py" class="text-danger mt-4">
            <i class="fas fa-sign-out-alt mr-2"></i> Logout
            </a>
        </div>

<div class="col-md-9 col-lg-10 main-content p-4">
<div class="container mt-2">
<h3 class = "text-center">Search Results</h3>
""")

if results:
    count = 0

    for q in results.values():
        count += 1
        collapse_id = f"collapseAns{count}"

        print(f"""
        <div class="card mb-4 shadow-sm">
        <div class="card-body">

        <h5>{q['question']}</h5>
        <small class="text-muted">Asked on: {q['created']}</small>
        <hr>

        <button class="btn btn-sm btn-primary mb-2"
                data-toggle="collapse"
                data-target="#{collapse_id}">
            View Answers
        </button>

        <div id="{collapse_id}" class="collapse">
        """)

        if q["answers"]:
            print("<h6 class='text-success mt-2'>Answers:</h6>")

            for ans, time in q["answers"]:
                print(f"""
                <div class="border rounded p-2 mb-2 bg-light">
                <b>{ans}</b><br>
                <small class="text-muted">Answered on: {time}</small>
                </div>
                """)
        else:
            print("""
            <div class="text-muted mt-2">
            No answers yet
            </div>
            """)

        print("""
        </div>
        </div>
        </div>
        """)
else:
    print("""
    <div class="alert alert-warning">
    No results found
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
