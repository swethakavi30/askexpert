#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql,smtplib
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

query = """SELECT specialist_id, name, email, password FROM specialists WHERE status='Approved' """
cur.execute(query)
res = cur.fetchall()

q = """
SELECT s.*, c.category_name 
FROM specialists s
JOIN categories c ON s.category_id = c.category_id
WHERE s.status='Approved'
"""
cur.execute(q)
result = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>All Specialists</title>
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
}

/* FIXED SIDEBAR */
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

/* MAIN CONTENT SCROLL */
main {
    margin-left: 230px;
    height: 100vh;
    overflow-y: auto;
}

/* MOBILE */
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
}

.table td {
    vertical-align: middle;
}

.table-hover tbody tr:hover {
    background: #f1f6ff;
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

.modal-header {
    background: linear-gradient(135deg, #343a40, #212529);
    color: #fff;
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
        <i class="fas fa-user-shield fa-lg text-white"></i>
        </div>

        <h5 class="mb-0 font-weight-bold py-3 border-bottom">
        Admin Panel
        </h5>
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

<div class="container-fluid">
<h2 class="text-center">Approved Specialists</h2>

<div class="table-responsive">
<table class="table table-bordered table-hover">

<tr>
<th>S.No</th>
<th>Name</th>
<th>Email</th>
<th>Phone</th>
<th>Profile</th>
<th>Details</th>
<th>Status</th>
<th>Created At</th>
<th>Actions</th>
</tr>
""")

sino = 1

for i in result:
    timestamp_string = str(i[17])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
    formatted_date = datetime_object.strftime("%d-%m-%Y")

    timestamp_string = str(i[7])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d")
    dob_date = datetime_object.strftime("%d-%m-%Y")

    current_pass = i[19]

    print(f"""
<tr>
<td>{sino}</td>
<td>{i[1]}</td>
<td>{i[2]}</td>
<td>{i[3]}</td>
<td><img src="images/{i[4]}" width="60" height="60"></td>
<td>
<button class="btn btn-info btn-sm" data-toggle="modal" data-target="#viewModal{sino}">
View
</button>

<div class="modal fade" id="viewModal{sino}">
<div class="modal-dialog modal-lg">
<div class="modal-content">
<div class="modal-header bg-dark text-white">
<h5 class="modal-title">Specialist Details</h5>
<button type="button" class="close text-white" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body text-left">
<table class="table table-bordered">
<tr><th>Category</th><td>{i[20]}</td></tr>
<tr><th>Qualification</th><td>{i[6]}</td></tr>
<tr><th>DOB</th><td>{dob_date}</td></tr>
<tr><th>Street</th><td>{i[8]}</td></tr>
<tr><th>City</th><td>{i[9]}</td></tr>
<tr><th>State</th><td>{i[10]}</td></tr>
<tr><th>Pincode</th><td>{i[11]}</td></tr>
<tr><th>Work ID</th><td><img src="images/{i[12]}" width="60" height="60"></td></tr>
<tr><th>College</th><td>{i[13]}</td></tr>
<tr><th>Username</th><td>{i[18]}</td></tr>
<tr><th>Password</th><td>*****</td></tr>
</table>
</div>

<div class="modal-footer">
<button class="btn btn-secondary" data-dismiss="modal">Close</button>
</div>

</div>
</div>
</div>
</td>

<td>{i[16]}</td>
<td>{formatted_date}</td>

<td>
<button class="btn btn-warning btn-sm" data-toggle="modal" data-target="#editPass{sino}">
<i class="fas fa-key"></i>
</button>

<form method="post" style="display:inline;">
<input type="hidden" name="specialist_id" value="{i[0]}">
<input type="submit" class="btn btn-danger btn-sm" name="block" value="Block">
</form>

<div class="modal fade" id="editPass{sino}">
<div class="modal-dialog">
<div class="modal-content">
<form method="post">

<div class="modal-header">
<h5 class="modal-title">Update Password</h5>
<button type="button" class="close text-white" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body text-left">
<input type="hidden" name="specialist_id" value="{i[0]}">

<div class="form-group">
<label>Current Password:</label>
<input type="text" class="form-control" value="{current_pass}" readonly>
</div>

<div class="form-group">
<label>New Password for <b>{i[1]}</b>:</label>
<input type="password" name="new_password" class="form-control" required>
</div>
</div>

<div class="modal-footer">
<button type="button" class="btn btn-secondary" data-dismiss="modal">Cancel</button>
<input type="submit" name="update_pass" class="btn btn-primary" value="Update">
</div>

</form>
</div>
</div>
</div>
</td>

</tr>
""")

    sino += 1

print("""
</table>
</div>
</div>

</main>

<script>
function toggleSidebar() {
    document.querySelector('.sidebar').classList.toggle('active');
}
</script>

</body>
</html>
""")

Block = form.getvalue("block")
Update_Pass = form.getvalue("update_pass")
Specialist_id = form.getvalue("specialist_id")
New_Password = form.getvalue("new_password")

if Block != None:
    cur.execute("UPDATE specialists SET status='blocked' WHERE specialist_id=%s", (Specialist_id,))
    con.commit()
    print("<script>alert('Specialist blocked successfully!');</script>")

if Update_Pass != None:
    cur.execute("UPDATE specialists SET password=%s WHERE specialist_id=%s", (New_Password, Specialist_id))
    con.commit()

    cur.execute("SELECT name, email FROM specialists WHERE specialist_id=%s", (Specialist_id,))
    specialist = cur.fetchone()
    name, email = specialist[0], specialist[1]

    if email != None:
        fromadd = "swethakavi30@gmail.com"
        ppassword = 'syhi qfne uoqv unzz'
        toadd = email

        subject = "Specialist Account"
        body = f"""SPECIALIST ACCOUNT DETAILS
Dear {name}

Your account password has been updated.
Password: {New_Password}
"""

        msg = f"Subject: {subject}\n\n{body}"

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(fromadd, ppassword)
        server.sendmail(fromadd, toadd, msg)
        server.quit()

    print("""
<script>
alert('Password updated and Email Sent');
</script>
""")
