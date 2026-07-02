#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-Type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
from datetime import datetime

cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")

query = """SELECT * FROM users WHERE status='Active' """
cur.execute(query)
res = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>All Users</title>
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

    /* Sidebar FIXED */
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

    /* Main content scrollable */
    main {
        margin-left: 220px;
        height: 100vh;
        overflow-y: auto;
        padding: 20px;
    }

    /* Mobile responsive */
    @media (max-width: 768px) {
        .sidebar {
            position: fixed;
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
        border: none;
    }

    .table td {
        vertical-align: middle;
    }

    .table-hover tbody tr:hover {
        background: #f1f6ff;
        transition: 0.2s;
    }

    img {
        border-radius: 50%;
        border: 2px solid #dee2e6;
    }

    .btn {
        border-radius: 20px;
        padding: 5px 12px;
        font-size: 13px;
    }

    .btn-success {
        background: linear-gradient(135deg, #28a745, #1e7e34);
        border: none;
    }

    .btn-danger {
        background: linear-gradient(135deg, #dc3545, #a71d2a);
        border: none;
    }

    .btn-info {
        background: linear-gradient(135deg, #17a2b8, #117a8b);
        border: none;
    }

    .btn:hover {
        transform: scale(1.05);
    }

    .modal-content {
        border-radius: 12px;
    }

    .modal-header {
        background: linear-gradient(135deg, #343a40, #212529);
        color: #fff;
    }

    .modal-body table {
        border-radius: 10px;
        overflow: hidden;
    }
    </style>
</head>
""")

print(f"""
<body>

<!-- Mobile Navbar -->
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

        <h5 class="mb-0 font-weight-bold text-white py-3 border-bottom">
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

<main>
<div class="container-fluid">
    <h2 class="text-center">Registered Users</h2>

    <div class="table-responsive">
    <table class="table table-bordered table-hover">
        <tr>
            <th>S.No</th>
            <th>Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Profile</th>
            <th>Password</th>
            <th>Status</th>
            <th>Created At</th>
            <th>Actions</th>
        </tr>
""")

sino = 1
for i in res:
    timestamp_string = str(i[23])
    datetime_object = datetime.strptime(timestamp_string, "%Y-%m-%d %H:%M:%S")
    formatted_date = datetime_object.strftime("%d-%m-%Y")

    print(f"""
        <tr>
            <td>{sino}</td>
            <td>{i[1]}</td>
            <td>{i[2]}</td>
            <td>{i[4]}</td>
            <td><img src="images/{i[13]}" width="60" height="60"></td>
            <td>*****</td>
            <td>{i[24]}</td>
            <td>{formatted_date}</td>
            <td>
                <form method="post" enctype="multipart/form-data" style="display:inline;">
                    <input type="hidden" name="user_id" value="{i[0]}">
                    <input type="submit" class="submit btn btn-danger" name="block" value="Block">
                </form>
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
    document.getElementById("sidebarMenu").classList.toggle("show");
}
</script>

</body>
</html>
""")

Block = form.getvalue("block")
if Block != None:
    cur.execute("UPDATE users SET status='Blocked' WHERE user_id=%s", (User_id,))
    con.commit()
    print("""
        <script>
            alert("User blocked successfully!");
        </script>
        """)
