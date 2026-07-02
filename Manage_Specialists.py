#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

q = """
SELECT s.*, c.category_name 
FROM specialists s
JOIN categories c ON s.category_id = c.category_id
WHERE s.status='pending'
"""
cur.execute(q)
res = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<title>Autogenerate Password</title>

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
    box-shadow: 2px 0 10px rgba(0,0,0,0.1);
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

h2 {
    font-weight: 470;
    color: black;
    margin-bottom: 20px;
}

.table {
    background: #fff;
    border-radius: 12px;
    overflow: hidden;
}

.table th {
    background: linear-gradient(135deg, #343a40, #212529);
    color: #fff;
    padding: 10px
}

.table-hover tbody tr:hover {
    background: #f1f6ff;
}
.table td {
    padding: 10px
}
img {
    border-radius: 50%;
    border: 2px solid #dee2e6;
}

.btn {
    border-radius: 20px;
}

.modal-content {
    border-radius: 12px;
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
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<main class="p-4">
<h2 class="text-center">Password Generate - Specialist Table</h2>

<div class="container mt-4">
<div class="table-responsive w-100">
<table class="table table-bordered table-striped table-hover table-sm text-center">
<tr>
<th>S.No</th>
<th>Name</th>
<th>Registered at</th>
<th>Email</th>
<th>Phone</th>
<th>Profile</th>
<th>Status</th>
<th>View</th>
<th>Authenticate</th>
</tr>
""")

sino = 0
modals = ""

for i in res:
    timestamp_string = str(i[17])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
    formatted_date = datetime_object.strftime("%d-%m-%Y")

    timestamp_string = str(i[7])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d")
    dob_date = datetime_object.strftime("%d-%m-%Y")

    sino += 1

    print(f"""
<tr>
<td>{sino}</td>
<td>{i[1]}</td>
<td>{formatted_date}</td>
<td>{i[2]}</td>
<td>{i[3]}</td>
<td><img src="images/{i[4]}" width="45" height="45" style="object-fit:cover;"></td>
<td>{i[16]}</td>
<td><button class="btn btn-info btn-sm" data-toggle="modal" data-target="#viewModal{sino}">View</button></td>
<td>
<form method="post" style="display:inline-flex;">
<input type="hidden" name="specialist_id" value="{i[0]}">
<input type="submit" name="approve" value="Approve" class="btn btn-success btn-sm mr-1">
<input type="submit" name="reject" value="Reject" class="btn btn-danger btn-sm">
</form>
</td>
</tr>
""")

    modals += f"""
<div class="modal fade" id="viewModal{sino}">
<div class="modal-dialog modal-lg">
<div class="modal-content">
<div class="modal-header bg-dark text-white">
<h5 class="modal-title">Specialist Details</h5>
<button class="close text-white" data-dismiss="modal">&times;</button>
</div>
<div class="modal-body">
<table class="table table-bordered">
<tr><th>Category</th><td>{i[20]}</td></tr>
<tr><th>Qualification</th><td>{i[6]}</td></tr>
<tr><th>DOB</th><td>{dob_date}</td></tr>
<tr><th>City</th><td>{i[9]}</td></tr>
<tr><th>Work ID</th><td><img src="images/{i[12]}" width="150"></td></tr>
<tr><th>College</th><td>{i[13]}</td></tr>
</table>
</div>
</div>
</div>
</div>
"""

print("</table></div></div>")
print(modals)

print("""
</main>

<script>
function toggleSidebar() {
    document.querySelector('.sidebar').classList.toggle('active');
}
</script>

</body>
</html>
""")

Specialist_id = form.getvalue("specialist_id")
Approve = form.getvalue("approve")
Reject = form.getvalue("reject")

if Approve != None:
    cur.execute("UPDATE specialists SET status='Approved' WHERE specialist_id=%s", (Specialist_id,))
    con.commit()

    print(f"""
<script>
alert("Specialist Approved");
location.href="Specialist_Auto_Gen.py?specialist_id={Specialist_id}";
</script>
""")

if Reject != None:
    cur.execute("UPDATE specialists SET status='rejected' WHERE specialist_id=%s", (Specialist_id,))
    con.commit()

    print("""
<script>
alert("Specialist Rejected");
location.href="Manage_Specialists.py";
</script>
""")
