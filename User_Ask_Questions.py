#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql, json
cgitb.enable()
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")
User_id = User_id[0]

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

cur.execute("SELECT category_id, category_name FROM categories")
categories = cur.fetchall()

cur.execute("""
    SELECT specialist_id, name, category_id, profile_image 
    FROM specialists 
    WHERE status='approved'
""")
all_specialists = cur.fetchall()
specialist_json = json.dumps(all_specialists)

print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Ask Questions</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.slim.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/popper.js@1.16.1/dist/umd/popper.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/js/bootstrap.min.js"></script>

<style>
body {
    background: linear-gradient(to right, #eef2f3, #ffffff);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}

/* FIXED SIDEBAR */
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 250px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #1a252f);
    box-shadow: 2px 0 10px rgba(0,0,0,0.1);
    overflow-y: auto;
    z-index: 1000;
}

.sidebar a {
    color: #ddd;
    display: block;
    padding: 12px 20px;
    text-decoration: none;
    transition: 0.3s;
}

.sidebar a:hover,
.sidebar a.active {
    background: rgba(255,255,255,0.1);
    color: #fff;
    border-radius: 8px;
}

.user-img {
    width: 70px;
    height: 70px;
    border-radius: 50%;
    border: 3px solid #fff;
}

/* MAIN CONTENT SCROLL */
.main-content {
    margin-left: 250px;
    height: 100vh;
    overflow-y: auto;
    padding: 20px;
}

/* MOBILE RESPONSIVE */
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

    .menu-btn {
        position: fixed;
        top: 15px;
        left: 15px;
        z-index: 1100;
    }
}

h2 {
    font-weight: 600;
}
.card {
    border: none;
    border-radius: 15px;
}
.card.shadow-lg {
    box-shadow: 0 8px 25px rgba(0,0,0,0.1); 
}
.form-control {
    border-radius: 10px;
}
.btn-primary {
    background: linear-gradient(45deg, #007bff, #00c6ff);
    border: none;
    border-radius: 25px;
}
.btn-outline-secondary {
    border-radius: 25px;
}
.card.border-info {
    border-radius: 12px;
    border-left: 4px solid #17a2b8 !important;
    background: #f8fcff;
}
.card:hover {
    transform: translateY(-3px);
    transition: 0.3s;
}
</style>

<script>
let specialists = """ + specialist_json + """;

function toggleMenu() {
    document.querySelector(".sidebar").classList.toggle("active");
}

function openModal() {
    let category = document.getElementById("category").value;
    let list = document.getElementById("specialistList");

    list.innerHTML = "";
    let found = false;

    specialists.forEach(s => {
        if (s[2] == category) {
            found = true;

            let btn = document.createElement("button");
            btn.className = "list-group-item list-group-item-action d-flex align-items-center";

            let img = document.createElement("img");
            img.src = "images/" + s[3];
            img.style.width = "40px";
            img.style.height = "40px";
            img.style.borderRadius = "50%";
            img.style.marginRight = "10px";

            let name = document.createElement("span");
            name.innerText = s[1];

            btn.appendChild(img);
            btn.appendChild(name);

            btn.onclick = function() {
                document.getElementById("selectedSpecialist").value = s[0];
                document.getElementById("selectBtn").innerText = s[1];
                $('#specModal').modal('hide');
            };

            list.appendChild(btn);
        }
    });

    if (!found) {
        let msg = document.createElement("div");
        msg.className = "text-danger";
        msg.innerText = "No specialists available for this category";
        list.appendChild(msg);
    }
}

function toggleSpecialist() {
    let mode = document.querySelector('input[name="mode"]:checked').value;
    let btn = document.getElementById("selectBtn");

    if (mode === "specific") {
        btn.disabled = false;
    } else {
        btn.disabled = true;
        btn.innerText = "Select Specialist";
    }
}

window.onload = toggleSpecialist;
</script>
</head>
""")

print(f"""
<body>

<button class="btn btn-dark d-md-none menu-btn" onclick="toggleMenu()">
<i class="fas fa-bars"></i>
</button>

<div class="sidebar">
    <div class="text-center py-3 border-bottom">
        <img src="images/{user_data[13]}" class="user-img mb-2">
        <h6 class="text-white">{user_data[1]}</h6>
    </div>

    <a href="User_Dashboard.py?user_id={User_id}">
        <i class="fas fa-home mr-2"></i>Dashboard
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
        <i class="fas fa-list mr-2"></i> My Q&A
    </a>
    <a href="Users_To_Chat.py?user_id={User_id}">
        <i class="fas fa-comments mr-2"></i>Chat 
    </a>
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<div class="main-content">
<div class="container my-5">

<div class="text-center mb-4">
    <h2 class="font-weight-bold text-primary">
        <i class="fas fa-question-circle"></i> Ask an Expert
    </h2>
    <p class="text-muted">Get trusted answers from verified specialists.</p>
</div>

<div class="card shadow-lg mb-4">
<div class="card-body">

<form method="post">

<input type="hidden" name="user_id" value="{User_id}">
<input type="hidden" name="specialist_id" id="selectedSpecialist">

<div class="form-group">
<label class="font-weight-bold">Select Category</label>
<select id="category" name="category_id" class="form-control" required>
<option disabled selected>---Select Category---</option>
""")

for cid, cname in categories:
    print(f'<option value="{cid}">{cname}</option>')

print(f"""
</select>
</div>

<div class="form-group">
<label class="font-weight-bold">Ask Type</label><br>

<input type="radio" name="mode" value="all" checked onchange="toggleSpecialist()"> Ask to All Specialists<br>

<input type="radio" name="mode" value="specific" onchange="toggleSpecialist()"> Ask to Specific Specialist
</div>

<div class="form-group">
<label class="font-weight-bold">Select Specialist</label><br>

<button type="button" id="selectBtn" class="btn btn-info"
onclick="openModal()" data-toggle="modal" data-target="#specModal" disabled>
Select Specialist
</button>
</div>

<div class="form-group">
<label class="font-weight-bold">Your Question</label>
<textarea name="question_text" rows="6" class="form-control"
placeholder="Describe your problem clearly..." required></textarea>
</div>

<div class="text-right mt-4">
<input type="reset" value="Clear" class="btn btn-outline-secondary px-4 mr-2">
<input type="submit" name="submit" value="Submit" class="btn btn-primary px-5">
</div>

</form>
</div>
</div>

<div class="card border-info shadow-sm">
<div class="card-body">
<h5 class="text-info font-weight-bold">
<i class="fas fa-lightbulb"></i> Tips for getting good answers quickly
</h5>
<ul class="mb-0">
<li>Make sure your question has not been asked already</li>
<li>Keep your question short and to the point</li>
<li>Provide relevant details if needed</li>
<li>Double-check grammar and spelling</li>
</ul>
</div>
</div>

</div>
</div>

<div class="modal fade" id="specModal">
<div class="modal-dialog">
<div class="modal-content">

<div class="modal-header">
<h5>Select Specialist</h5>
<button class="close" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body">
<div id="specialistList" class="list-group"></div>
</div>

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

if form.getvalue("submit"):
    category_id = form.getvalue("category_id")
    question_text = form.getvalue("question_text")
    mode = form.getvalue("mode")

    if mode == "all":
        specialist_id = None
    else:
        specialist_id = form.getvalue("specialist_id")

    cur.execute("""
        INSERT INTO questions(user_id, category_id, question_text, specialist_id, status)
        VALUES (%s, %s, %s, %s, %s)
    """, (User_id, category_id, question_text, specialist_id, "pending"))

    con.commit()

    print(f"""
    <script>
    alert("Your question has been submitted successfully.");
    location.href="User_Ask_Questions.py?user_id={User_id}";
    </script>
    """)
