#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime
cgitb.enable()

con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
Specialist_id = form.getvalue("specialist_id")
search_query = form.getvalue("search")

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

cur.execute("SELECT name, profile_image, category_id FROM specialists WHERE specialist_id=%s",(Specialist_id,))
spec = cur.fetchone()

spec_name = spec[0]
spec_img = spec[1]
spec_cat = spec[2]

cur.execute(""" 
SELECT answer_id, question_id, answer_text, submitted_date, rating 
FROM answers WHERE specialist_id=%s
""", (Specialist_id,))
answers = cur.fetchall()

filtered_answers = []

if search_query:
    search_lower = search_query.lower()
    for ans in answers:
        answer_id, question_id, answer_text, answered_at, rating = ans

        cur.execute("""
        SELECT q.question_text, u.name, q.created_at
        FROM questions q
        JOIN users u ON q.user_id = u.user_id
        WHERE q.question_id=%s
        """, (question_id,))
        q = cur.fetchone()

        question_text = q[0]
        asked_by = q[1]
        question_date = q[2]

        try:
            answered_dt = datetime.strptime(str(answered_at), "%Y-%m-%d %H:%M:%S")
            answer_year = str(answered_dt.year)
        except:
            answer_year = ""

        if (search_lower in question_text.lower() or
            search_lower in answer_text.lower() or
            search_lower == answer_year):
            filtered_answers.append(ans)
else:
    filtered_answers = answers

print("""
<!DOCTYPE html>
<html>
<head>
<title>My Answers</title>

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
}
.sidebar a:hover {
    background: rgba(255,255,255,0.1);
    color: #fff;
}
.profile-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #fff;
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
        <img src="images/{spec_img}" class="profile-img mb-2">
        <h6 class="text-white">{spec_name}</h6>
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

<h3 class="mb-4 text-center">My Answers</h3>

<form class="mb-4" method="post">
    <input type="hidden" name="specialist_id" value="{Specialist_id}">
    <input type="hidden" name="password" value="{session_password}">
    <div class="input-group">
        <input type="text" class="form-control" name="search" placeholder="Search by keyword or year..." value="{search_query if search_query else ''}">
        <div class="input-group-append">
            <button class="btn btn-primary text-white"><i class="fas fa-search"></i></button>
        </div>
    </div>
</form>

<div class="row">
""")

for ans in filtered_answers:
    answer_id, question_id, answer_text, answered_at, rating = ans

    cur.execute("""
    SELECT q.question_text, u.name, q.created_at
    FROM questions q
    JOIN users u ON q.user_id = u.user_id
    WHERE q.question_id=%s
    """, (question_id,))
    q = cur.fetchone()

    question_text = q[0]
    asked_by = q[1]
    question_date = q[2]

    dt_q = datetime.strptime(str(question_date), "%Y-%m-%d %H:%M:%S")
    question_date_fmt = dt_q.strftime("%d-%m-%Y")

    dt = datetime.strptime(str(answered_at), "%Y-%m-%d %H:%M:%S")
    answered_dt = dt.strftime("%d-%m-%Y")

    cur.execute("""
    SELECT a.answer_text, s.name, a.submitted_date, a.rating
    FROM answers a 
    JOIN specialists s ON a.specialist_id = s.specialist_id
    WHERE a.question_id=%s AND a.specialist_id != %s
    """, (question_id, Specialist_id))
    other_answers = cur.fetchall()

    modal_id = f"modal_{answer_id}"

    print(f"""
    <div class="col-lg-12 mb-4">
        <div class="card shadow rounded h-100">
            <div class="card-header bg-primary text-white d-flex justify-content-between">
                <div>Question: {question_text}</div>
                <div class="text-right">
                    <small>{asked_by}</small><br>
                    <small>{question_date_fmt}</small>
                </div>
            </div>
            <div class="card-body">
                <p>{answer_text}</p>

                <div class="d-flex justify-content-between">
                    <button class="btn btn-info " data-toggle="modal" data-target="#{modal_id}">
                        View Other Expert Answers
                    </button>

                    <div class="text-right">
                        <small>{spec_name}</small><br>
                        <small>{answered_dt}</small><br>
                        <span class="badge badge-warning">{rating}</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """)

    print(f"""
    <div class="modal fade" id="{modal_id}">
        <div class="modal-dialog modal-lg">
            <div class="modal-content">
                <div class="modal-header bg-info text-white">
                    <h5>Other Expert Answers</h5>
                    <button class="close" data-dismiss="modal">&times;</button>
                </div>
                <div class="modal-body">
    """)

    if other_answers:
        for oa in other_answers:
            oa_text, oa_name, oa_date, oa_rating = oa
            dt2 = datetime.strptime(str(oa_date), "%Y-%m-%d %H:%M:%S")
            oa_date_fmt = dt2.strftime("%Y-%m-%d")

            print(f"""
            <div class="card mb-3">
                <div class="card-body">
                    <p>{oa_text}</p>
                    <small>{oa_name} | {oa_date_fmt} | {oa_rating}</small>
                </div>
            </div>
            """)
    else:
        print("<p>No other answers available.</p>")

    print("""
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
