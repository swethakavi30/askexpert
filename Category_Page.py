#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
import datetime
year = datetime.datetime.now().year
cgitb.enable()

con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<title>Category Page</title>

<style>
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
.navbar {
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .navbar-brand i {
        color: #fff;
    }
    .nav-link:hover {
        color:#D3D3D3 !important;
    }
/* Sidebar */
.side-nav {
    position: sticky;
    top: 20px;
    background: #fff;
    border-radius: 10px;
    padding: 15px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    min-width: 220px;
}

.side-nav h6 {
    font-size: 16px;
}

.side-nav a {
    display:block;
    padding:8px;
    border-radius:8px;
    color:#333;
    text-decoration:none;
    font-weight:500;
    font-size:14px;
}

.side-nav a:hover {
    background:#007bff;
    color:#fff;
}

/* Cards */
.card {
    border-radius: 12px;
    transition: 0.2s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.15);
}

.expert-img {
    width:80px;
    height:80px;
    border-radius:50%;
    object-fit:cover;
    display:block;
    margin: 10px auto;
    border:3px solid #007bff;
    padding:3px;
    background:#fff;
}

/* Category title */
.category-title {
    border-bottom:3px solid #007bff;
    display:inline-block;
    padding-bottom:5px;
    margin-bottom:10px;
    font-size:22px;
}

/* Category description */
.category-desc {
    font-size:15px;
    color:#6c757d;
    margin-bottom:16px;
}

/* Card text */
.card h6 {
    font-size:15px;
}

.card small {
    font-size:12px;
}

.card p {
    font-size:12px;
}

/* Button text */
.btn-sm {
    font-size:13px;
}

/* Layout spacing */
.container-fluid {
    padding-left: 25px;
    padding-right: 25px;
}

section {
    margin-bottom: 25px;
}

/* Category section styling */
section[id^="cat"] {
    background: #ffffff;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    margin-bottom: 25px;
    transition: 0.2s;
}

section[id^="cat"]:hover {
    box-shadow: 0 6px 18px rgba(0,0,0,0.12);
}

section[id^="cat"] {
    scroll-margin-top: 80px;
}
</style>
</head>
<body class="bg-light">
""")

# NAVBAR (UNCHANGED)
print("""
<nav class="navbar navbar-expand-lg navbar-dark bg-dark shadow">
        <a class="navbar-brand font-weight-bold" href="Home_Page.py">
            <i class="fas fa-user-graduate"></i> Ask Expert
        </a>

        <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#menu">
            <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="menu">
            <ul class="navbar-nav ml-auto">

                <li class="nav-item">
                    <a class="nav-link " href="Home_Page.py">Home</a>
                </li>

                <li class="nav-item dropdown">
                    <a class="nav-link active dropdown-toggle text-white" href="Category_Page.py" id="categoryLink" data-toggle="dropdown">Categories</a>
                    <div class="dropdown-menu category-menu">
""")

cur.execute("SELECT category_id, category_name FROM categories")
for cid, cname in cur.fetchall():
    print(f'<a class="dropdown-item" href="#cat{cid}">{cname}</a>')

print("""
</div>
</li>

<li class="nav-item dropdown">
<a class="nav-link dropdown-toggle text-white" href="#" data-toggle="dropdown">Login</a>
<div class="dropdown-menu dropdown-menu-right">
<a class="dropdown-item" href="Admin_Login.py">Admin</a>
<a class="dropdown-item" href="Specialist_Login.py">Specialist</a>
<a class="dropdown-item" href="User_Login.py">User</a>
</div>
</li>

<li class="nav-item dropdown">
<a class="nav-link dropdown-toggle text-white" href="#" data-toggle="dropdown">Register</a>
<div class="dropdown-menu dropdown-menu-right">
<a class="dropdown-item" href="Specialist_Registration.py">Specialist</a>
<a class="dropdown-item" href="User_Registration.py">User</a>
</div>
</li>

</ul>
</div>
</nav>
""")

print("""
<div class="container-fluid mt-4">
<div class="row">

<!-- Sidebar -->
<div class="col-lg-3 d-none d-lg-block">
<div class="side-nav">
<h4 class="text-dark font-weight-bold">Categories</h4>
""")

cur.execute("SELECT category_id, category_name FROM categories")
for cid, cname in cur.fetchall():
    print(f'<a href="#cat{cid}">{cname}</a>')

print("""
</div>
</div>

<!-- MAIN CONTENT -->
<div class="col-lg-9">
""")

cur.execute("SELECT category_id, category_name, description FROM categories")
for cid, cname, desc in cur.fetchall():

    print(f"""
    <section id="cat{cid}" class="mb-5">
    <h4 class="category-title">{cname}</h4>
    <p class="category-desc text-dark">{desc}</p>
    <div class="row">
    """)

    cur.execute("""
    SELECT specialist_id, name, qualification, profile_image, college_university 
    FROM specialists WHERE category_id=%s AND status='Approved'
    """, (cid,))

    data = cur.fetchall()

    if data:
        for sid, name, qual, img, college in data:
            print(f"""
            <div class="col-md-3 mb-4">
            <div class="card text-center p-3">

            <img src="images/{img}" class="expert-img">

            <h6 class="mt-3 font-weight-bold">{name}</h6>
            <small>{qual}</small>
            <p class="small mt-2">{college}</p>

            <a href="User_Registration.py" class="btn btn-primary btn-sm mt-2">
            Ask Expert
            </a>

            </div>
            </div>
            """)
    else:
        print('<div class="col-12 text-muted">No experts available</div>')

    print("</div></section>")


print("""
</div>
</div>
</div>
""")
print(f"""
    <footer class="bg-dark text-white text-center py-4 mt-5">
        <p class="mb-1">&copy; {year} Ask Expert Portal | All Rights Reserved</p>
        <p class="small text-muted">Integrated Knowledge and Expert Support System</p>
    </footer>
</body>
</html>
""")
