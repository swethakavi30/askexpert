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

cur.execute("SELECT COUNT(*) FROM questions WHERE user_id=%s", (User_id,))
q_count = cur.fetchone()[0]

cur.execute("""
    SELECT COUNT(a.answer_id)
    FROM answers a
    JOIN questions q
        ON a.question_id = q.question_id
    WHERE q.user_id=%s
""", (User_id,))
ans_count = cur.fetchone()[0]

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet"href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet"href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
<title>User Dashboard</title>

<style>
body {
    background: linear-gradient(135deg, #eef2f7, #f8f9fa);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 230px;
    height: 100%;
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

.bg-success {
    background: linear-gradient(135deg, #1cc88a, #13855c) !important;
    color:white !important;
}

.bg-primary {
    background: linear-gradient(135deg, #4e73df, #224abe) !important;
    color:white !important;
}

.btn-primary {
    border-radius:8px;
    box-shadow:0 3px 8px rgba(0,0,0,0.2);
}

.input-group {
    box-shadow:0 2px 10px rgba(0,0,0,0.1);
    border-radius:8px;
    overflow:hidden;
}

.form-control {
    border:none;
}

.form-control:focus {
    box-shadow:none;
}

h3, h4 {
    font-weight:600;
    color:#333;
}

.card-body {
    padding:20px;
}

.card.bg-success,
.card.bg-primary {
    color: #fff !important;
}

.card.bg-success h4,
.card.bg-primary h4 {
    color: #fff !important;
}
</style>

<script>
function toggleSidebar() {
    document.getElementById("sidebar").classList.toggle("active");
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

<div class="sidebar" id="sidebar">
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

<div class="main-content p-4">

<div class="d-flex justify-content-between align-items-center mb-4">
    <h3>User Dashboard</h3>

    <a href="User_Ask_Questions.py?user_id={User_id}" class="btn btn-primary">
        <i class="fas fa-plus"></i> Ask Question
    </a>
</div>

<div class="row">
    <div class="col-md-6 mb-3">
        <a href="User_My_Questions.py?user_id={User_id}" style="text-decoration:none;">
            <div class="card text-center bg-success">
                <div class="card-body">
                    <h4>{q_count}</h4>
                    Questions Asked
                </div>
            </div>
        </a>
    </div>

    <div class="col-md-6 mb-3">
        <a href="User_My_Questions.py?user_id={User_id}" style="text-decoration:none;">
            <div class="card text-center bg-primary">
                <div class="card-body">
                    <h4>{ans_count}</h4>
                    Answers Received
                </div>
            </div>
        </a>
    </div>
</div>

<div class="card mt-3">
    <div class="card-body text-center">
        <h4 class="font-weight-bold mb-3">Ask Your Queries</h4>

        <p class="text-muted">
        Ask your queries and get expert answers from our specialists.
        </p>

        <a href="User_Ask_Questions.py?user_id={User_id}" class="btn btn-primary">
        Start Questioning
        </a>
    </div>
</div>

<div class="card mt-3">
    <div class="card-body text-center p-4">
        <h4 class="font-weight-bold mb-3">
        <i class="fas fa-search mr-2 text-primary"></i>
        Search Your Question
        </h4>

        <p class="text-muted mb-4">
        Find answers quickly by keyword
        </p>

        <form method="get" action="User_Search_Results.py">
            <input type="hidden" name="user_id" value="{User_id}">

            <div class="d-flex justify-content-center">
                <div class="input-group w-50">
                    <input type="text" name="search" class="form-control" placeholder="Search question..." required>

                    <div class="input-group-append">
                        <button class="btn btn-primary">
                        <i class="fas fa-search"></i> Search
                        </button>
                    </div>
                </div>
            </div>
        </form>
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
