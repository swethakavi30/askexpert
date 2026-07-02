#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

keyword = form.getvalue("keyword")
category_id = form.getvalue("category")
year = form.getvalue("year")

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

cur.execute("SELECT category_id, category_name FROM categories ORDER BY category_name")
categories = cur.fetchall()

cur.execute("SELECT DISTINCT YEAR(created_at) FROM questions ORDER BY YEAR(created_at) DESC")
years = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Admin Dashboard - Q&A Records</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>
    <style>
     body { 
        background: linear-gradient(135deg, #eef2f7, #f8f9fa);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        overflow: hidden;
    }

    /* Fixed Sidebar */
    .sidebar { 
        position: fixed;
        top: 0;
        left: 0;
        height: 100vh;
        width: 220px;
        background: linear-gradient(180deg, #2c3e50, #343a40);
        box-shadow: 2px 0 10px rgba(0,0,0,0.1);
        overflow-y: auto;
        z-index: 1000;
    }

    .sidebar a {
        color:#fff; 
        display:block; 
        padding:12px; 
        text-decoration:none; 
        transition: 0.3s;
        border-radius: 5px;
        margin: 3px 8px;
    }

    .sidebar a:hover {
        background:#495057; 
        padding-left:18px;
    }

    /* Scrollable main content */
    main {
        margin-left: 220px;
        height: 100vh;
        overflow-y: auto;
        padding: 20px;
    }

    /* Responsive */
    @media (max-width: 768px) {
        .sidebar {
            left: -220px;
            transition: 0.3s;
        }
        .sidebar.show {
            left: 0;
        }
        main {
            margin-left: 0;
        }
    }

    .table {
        background: #fff;
        border-radius: 12px;
        overflow: hidden;
    }
    .table th {
        background: linear-gradient(135deg, #343a40, #212529);
        color: #fff;
        border: none;
    }
    .table td {
        vertical-align: middle;
    }
    .table-hover tbody tr:hover {
        background: #f1f6ff;
        transition: 0.2s;
    }
    .btn-info {
        background: linear-gradient(135deg,#4e73df,#224abe);
        border:none;
    }
    .btn-info:hover {
        background: linear-gradient(135deg,#224abe,#4e73df);
    }
    .modal-header {
        border-bottom:none;
    }
    .modal-body {
        font-size: 14px;
    }
    .badge-warning {
        font-size: 14px;
        padding: 6px 10px;
    }
    </style>
</head>
<body>

<nav class="navbar navbar-dark bg-dark d-md-none">
    <button class="navbar-toggler" type="button" onclick="toggleSidebar()">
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

    <a href="All_QA.py"><i class="fas fa-database mr-2"></i>Q&A Records</a>
    <a href="Likes.py"><i class="fas fa-star mr-2"></i>Likes</a>
    <a href="Home_Page.py" class="logout text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<main>
<h3 class="text-center text-dark mb-4">Q&A Records</h3>

<form method="post" class="mb-4">
<div class="form-row">
<div class="col-md-4 mb-2">
<input type="text" name="keyword" class="form-control" placeholder="Search by keyword">
</div>

<div class="col-md-3 mb-2">
<select name="category" class="form-control">
<option value="">All Categories</option>
""")

for c in categories:
    print(f'<option value="{c[0]}">{c[1]}</option>')

print("""
</select>
</div>

<div class="col-md-3 mb-2">
<select name="year" class="form-control">
<option value="">All Years</option>
""")

for y in years:
    year_val = y[0]
    print(f'<option value="{year_val}">{year_val}</option>')

print("""
</select>
</div>

<div class="col-md-2 mb-2">
<button class="btn btn-primary btn-block">Search</button>
</div>
</div>
</form>

<div class="table-responsive">
<table class="table table-bordered table-striped table-hover bg-white">
<thead>
<tr>
<th>S.No</th>
<th>Question</th>
<th>Asked By</th>
<th>Date</th>
<th>View</th>
</tr>
</thead>
<tbody>
""")

sno = 1
for q in all_questions:
    q_id, q_text, q_time, user_name, category_name = q
    dt = datetime.strptime(str(q_time), "%Y-%m-%d %H:%M:%S")
    q_time_str = dt.strftime("%d-%m-%Y")

    cur.execute("SELECT answer_text, specialist_id, submitted_date, rating FROM answers WHERE question_id=%s", (q_id,))
    answers = cur.fetchall()

    modal_id = f"modal{sno}"

    print(f"""
<tr>
<td>{sno}</td>
<td>{q_text}</td>
<td>{user_name}</td>
<td>{q_time_str}</td>
<td>
<button class="btn btn-sm btn-info" data-toggle="modal" data-target="#{modal_id}">View</button>
</td>
</tr>

<div class="modal fade" id="{modal_id}">
<div class="modal-dialog modal-lg">
<div class="modal-content">
<div class="modal-header bg-primary text-white">
<h5>Answer Details</h5>
<button class="close text-white" data-dismiss="modal">&times;</button>
</div>
<div class="modal-body">
""")

    if answers:
        for ans in answers:
            answer_text, specialist_id, a_time, rating = ans
            dt2 = datetime.strptime(str(a_time), "%Y-%m-%d %H:%M:%S")
            a_time_str = dt2.strftime("%d-%m-%Y")
            cur.execute("SELECT name FROM specialists WHERE specialist_id=%s", (specialist_id,))
            s = cur.fetchone()
            specialist_name = s[0] if s else "Unknown"

            print(f"""
<div class="row mb-3">
<div class="col-md-8"><p><b>Answer:</b><br>{answer_text}</p></div>
<div class="col-md-4">
<div class="d-flex justify-content-between align-items-start">
<div>
<p class="text-muted mb-1">{specialist_name}</p>
<p class="text-muted">{a_time_str}</p>
</div>
<span class="badge badge-warning p-2"><i class="fas fa-star"></i> {rating}</span>
</div>
</div>
</div><hr>
""")
    else:
        print("<p class='text-danger'>No answers yet</p>")

    print(f"""
</div>
<div class="modal-footer">
<button class="btn btn-secondary" data-dismiss="modal">Close</button>
</div>
</div>
</div>
</div>
""")

    sno += 1

print("""
</tbody>
</table>
</div>
</main>

<script>
function toggleSidebar() {
    document.getElementById("sidebarMenu").classList.toggle("show");
}
</script>

</body>
</html>
""")