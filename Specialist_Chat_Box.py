#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql
cgitb.enable()

con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()
User_id = form.getvalue("user_id")
Specialist_id = form.getvalue("specialist_id")
Uid = User_id
Sid = Specialist_id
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


Chat = form.getvalue("chat")
Send = form.getvalue("Send")

# INSERT CHAT
if Send != None and Chat:
    cur.execute("""
        INSERT INTO chat(user_id, specialist_id, message, type)
        VALUES(%s,%s,%s,%s)
    """, (Uid, Sid, Chat, "specialist"))
    con.commit()

cur.execute("""
SELECT * FROM chat 
WHERE user_id=%s AND specialist_id=%s
""", (Uid, Sid))
check_chat = cur.fetchone()

cur.execute("SELECT * FROM users WHERE user_id=%s", (Uid,))
user_data = cur.fetchone()

cur.execute("SELECT * FROM specialists WHERE specialist_id=%s", (Sid,))
spec_data = cur.fetchone()

spec_name = spec_data[1]
spec_cat = spec_data[5]
spec_img = spec_data[4]

cur.execute("""
SELECT * FROM chat 
WHERE user_id=%s AND specialist_id=%s 
ORDER BY chat_id ASC
""", (Uid, Sid))
msg = cur.fetchall()

print("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Specialist Chat Interface</title>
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
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 250px;
    height: 100vh;
    background: linear-gradient(180deg, #2c3e50, #343a40);
    box-shadow: 2px 0 10px rgba(0,0,0,0.15);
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
    color:white;
    padding:12px;
    display:block;
    text-decoration:none;
    margin:4px 8px;
    border-radius:6px;
    transition:0.3s;
}
.sidebar a:hover {
    background:#495057;
    padding-left:18px;
}
.profile-img {
    width:70px;
    height:70px;
    border-radius:50%;
    object-fit:cover;
    border:3px solid #fff;
}
.chat-box {
    max-width: 700px;
    height: 80vh;
    margin: auto;
    display: flex;
    flex-direction: column;
    border-radius: 15px;
    overflow: hidden;
    background: #fff;
}
.chat-header {
    background: linear-gradient(45deg, #007bff, #0056b3);
    color: white;
    padding: 15px;
    text-align: center;
}
.chat-body {
    flex: 1;
    padding: 15px;
    overflow-y: auto;
    background: #f1f3f6;
}
.chat-msg {
    padding: 10px 14px;
    margin: 6px 0;
    border-radius: 15px;
    display: inline-block;
    max-width: 70%;
}
.text-end {
    background: linear-gradient(45deg, #007bff, #0056b3);
    color: white;
    float: right;
    clear: both;
}
.text-start {
    background: #e4e6eb;
    float: left;
    clear: both;
}
.chat-footer {
    padding: 10px;
    border-top: 1px solid #ddd;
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
    <button class="navbar-toggler" type="button" onclick="toggleSidebar()">
        <span class="navbar-toggler-icon"></span>
    </button>
</nav>

<div class="sidebar" id="sidebarMenu">
    <div class="text-center py-3 border-bottom">
        <img src="images/{spec_img}" class="profile-img mb-2">
        <h6 class="text-white mb-0">{spec_name}</h6>
        <small class="text-light"> Expert</small>
    </div>

    <a href="Specialist_Dashboard.py?specialist_id={Sid}&password={session_password}">
        <i class="fas fa-home mr-2"></i>Dashboard
    </a>
    <a href="Specialist_Profile.py?specialist_id={Sid}&password={session_password}">
        <i class="fas fa-user mr-2"></i>Profile
    </a>
    <a href="View_Questions.py?specialist_id={Sid}&password={session_password}">
        <i class="fas fa-question-circle mr-2"></i>New Questions
    </a>
    <a href="My_Answers.py?specialist_id={Sid}&password={session_password}">
        <i class="fas fa-check mr-2"></i>My Answers
    </a>
    <a href="Experts_To_Chat.py?specialist_id={Sid}&password={session_password}">
        <i class="fas fa-comments mr-2"></i>Chat
    </a>
    <a href="Home_Page.py" class="text-danger mt-4">
        <i class="fas fa-sign-out-alt mr-2"></i>Logout
    </a>
</div>

<div class="main-content">

<div class="chat-box">
    <div class="chat-header">Chat with {user_data[1]}</div>
    <div class="chat-body">
""")

for m in msg:
    type = m[4]
    message = m[3]
    time = m[5]

    formatted_time = time.strftime("%I:%M %p")

    if type == 'user':
        print(f'''
        <div class="chat-msg text-start">
            {message}
            <div style="font-size:10px;color:gray;">{formatted_time}</div>
        </div>
        ''')
    elif type == 'specialist':
        print(f'''
        <div class="chat-msg text-end">
            {message}
            <div style="font-size:10px;color:#ddd;text-align:right;">{formatted_time}</div>
        </div>
        ''')

print(f"""
    </div>
    <div class="chat-footer">
        <form method="post">
            <input type="hidden" name="user_id" value="{Uid}">
            <input type="hidden" name="specialist_id" value="{Sid}">
            <input type="hidden" name="password" value="{session_password}">
            <div class="input-group">
                <input type="text" name="chat" class="form-control" placeholder="Type message..." required>
                <div class="input-group-append">
                    <input type="submit" name="Send" value="Send" class="btn btn-primary">
                </div>
            </div>
        </form>
    </div>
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
