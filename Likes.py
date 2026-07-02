#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

cur.execute("""
SELECT 
    a.answer_id,q.question_id,q.question_text,u.user_id,u.name,a.answer_text,
    a.rating,s.specialist_id,s.name,a.submitted_date FROM answers a
    JOIN questions q ON a.question_id = q.question_id
    JOIN users u ON q.user_id = u.user_id
    JOIN specialists s ON a.specialist_id = s.specialist_id
    WHERE a.rating > 0
""")
rows = cur.fetchall()

print("""
<!DOCTYPE html>
<html>
<head>
    <title>Admin Ratings</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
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
        color: #fff;
        display: block;
        padding: 12px;
        text-decoration: none;
        transition: 0.3s;
        border-radius: 5px;
        margin: 4px 8px;
    }

    .sidebar a:hover {
        background: #495057;
        padding-left: 18px;
    }

    .sidebar a.logout-link {
        color: #ff4d4d !important; 
        font-weight: 600;
        margin-top: 20px;
    }

    /* Scrollable Main Content */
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

    h3 {
        font-weight: 600;
        color: #343a40;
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

    .badge-success {
        font-size: 14px;
        padding: 6px 10px;
        border-radius: 8px;
    }

    .btn-info {
        background: linear-gradient(135deg, #36b9cc, #258391);
        border: none;
        transition: 0.3s;
    }

    .btn-info:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }

    .modal-content {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 6px 25px rgba(0,0,0,0.15);
    }

    .modal-header {
        background: linear-gradient(135deg, #4e73df, #224abe);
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
            <i class="fas fa-user-shield fa-lg"></i>
        </div>
        <h5 class="mb-0 font-weight-bold text-white py-3 border-bottom">Admin Panel</h5>
    </div>

    <a href="Admin_Dashboard.py"><i class="fas fa-home mr-2"></i>Dashboard</a>

    <a data-toggle="collapse" href="#specialistMenu"><i class="fas fa-user-tie mr-2"></i>Manage Expert</a>
    <div id="specialistMenu" class="collapse pl-3">
        <a href="Manage_Specialists.py">All</a>
        <a href="Approved_Specialists.py">Approved</a>
        <a href="Rejected_Specialists.py">Rejected</a>
    </div>

    <a data-toggle="collapse" href="#userMenu"><i class="fas fa-users mr-2"></i>Manage Users</a>
    <div id="userMenu" class="collapse pl-3">
        <a href="View_Users.py">All</a>
        <a href="Blocked_Users.py">Blocked</a>
    </div>

    <a href="All_QA.py"><i class="fas fa-database mr-2"></i>Q&A Records</a>
    <a href="Likes.py"><i class="fas fa-star mr-2"></i>Likes</a>
    <a href="Home_Page.py" class="logout-link">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<main>
<div class="container mt-3">
    <h3 class="mb-4 text-center">Rated Questions & Answers</h3>

    <table class="table table-bordered table-hover shadow">
        <thead>
            <tr>
                <th>S.No</th>
                <th>Question</th>
                <th>User</th>
                <th>Rating</th>
                <th>Action</th>
            </tr>
        </thead>
        <tbody>
""")

serial = 1
for row in rows:
    ans_id = row[0]
    qid = row[1]
    qtext = row[2]
    uid = row[3]
    uname = row[4]
    ans_text = row[5]
    rating = row[6]
    sid = row[7]
    sname = row[8]
    atime = row[9]

    formatted_time = atime.strftime("%d-%m-%Y")
    modal_id = f"viewModal{ans_id}"

    print(f"""
        <tr>
            <td>{serial}</td>
            <td>{qtext}</td>
            <td>{uname}</td>
            <td><span class="badge badge-success">{rating}</span></td>
            <td><button class="btn btn-info btn-sm" data-toggle="modal" data-target="#{modal_id}">View</button></td>
        </tr>

        <div class="modal fade" id="{modal_id}">
            <div class="modal-dialog modal-lg">
                <div class="modal-content">
                    <div class="modal-header">
                        <h5>Answer Details</h5>
                        <button class="close text-white" data-dismiss="modal">&times;</button>
                    </div>
                    <div class="modal-body">
                        <p><b>Answer:</b><br>{ans_text}</p>
                        <hr>
                        <p><b>Specialist:</b> {sname}</p>
                        <p><b>Answered Time:</b> {formatted_time}</p>
                    </div>
                    <div class="modal-footer">
                        <button class="btn btn-secondary" data-dismiss="modal">Close</button>
                    </div>
                </div>
            </div>
        </div>
    """)
    serial += 1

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
