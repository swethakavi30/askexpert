#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")
import cgi, cgitb, pymysql, os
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
    <title>Ask Expert | Home Page</title>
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
    .dropdown-menu a:hover {
        background-color: #f0f8ff;
        color: #007bff !important;
    }
    .jumbotron {
        background: linear-gradient(135deg, #007bff, #00c6ff);
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    .card {
        border-radius: 12px;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.15);
    }
    .card h5, .card h6 {
        letter-spacing: 0.5px;
    }
    .btn-primary {
        border-radius: 50px;
        transition: background 0.3s;
    }
    .btn-primary:hover {
        background: linear-gradient(45deg, #00c6ff, #007bff);
        color: #fff;
    }
    .btn-dark {
        border-radius: 50px;
        transition: background 0.3s;
    }
    #faqAccordion .card-header button {
        text-decoration: none;
        font-weight: 600;
        color: #007bff;
        transition: color 0.3s;
    }
    .modal-content {
        border-radius: 15px;
    }
    .custom-file-label::after {
        background-color: #007bff;
        color: #fff;
        border-radius: 0 10px 10px 0;
    }
    .category-menu {
        min-width: 230px !important;
        transform: translateX(-30px);
        border-radius: 10px;
        box-shadow: 0 8px 15px rgba(0,0,0,0.15);
    }
    section h2 {
        position: relative;
        display: inline-block;
        padding-bottom: 8px;
    }
    section h2::after {
        content: '';
        width: 50%;
        height: 3px;
        background: #007bff;
        display: block;
        margin: 5px auto 0;
        border-radius: 2px;
    }
    </style>
    <script>
    function toggleUserFields(){
    
    var type=document.getElementsByName("user_type")[0].value;
    
    document.getElementById("studentFields").style.display="none";
    document.getElementById("workingFields").style.display="none";
    
    if(type==="Student"){
    document.getElementById("studentFields").style.display="block";
    }
    else if(type==="Working Professional"){
    document.getElementById("workingFields").style.display="block";
    }
    
    }
    
    </script>

<script>
document.getElementById("categoryLink").addEventListener("click", function(e) {
    if (window.innerWidth > 992) {  
        window.location = "Category_Page.py";
    }
});
</script>

<script>
function validateForm() {
    var form = document.forms["reg"];
    var valid = true;

    document.querySelectorAll("small").forEach(e => e.innerHTML = "");

    if(form["name"].value.trim() == "") {
        document.getElementById("nameError").innerHTML = "Enter name";
        valid = false;
    }

    if(form["email"].value.trim() == "") {
        document.getElementById("emailError").innerHTML = "Enter email";
        valid = false;
    }

    if(form["phone"].value.trim() == "") {
        document.getElementById("phoneError").innerHTML = "Enter phone";
        valid = false;
    }

    if(form["password"].value.trim() == "") {
        document.getElementById("passwordError").innerHTML = "Enter password";
        valid = false;
    }

    return valid;
}
</script>
</head>
""")
print(f"""
<body class="bg-light">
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
                    <a class="nav-link active" href="Home_Page.py">Home</a>
                </li>

                <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle text-white" href="Category_Page.py" id="categoryLink" data-toggle="dropdown">Categories</a>
                    <div class="dropdown-menu category-menu">
""")

cur.execute("SELECT category_id, category_name FROM categories")
for cid, cname in cur.fetchall():
    print(f'<a class="dropdown-item" href="Category_Page.py#cat{cid}">{cname}</a>')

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
    <div class="jumbotron jumbotron-fluid bg-primary text-white text-center mb-0">
        <div class="container py-5">
            <h1 class="display-4 font-weight-bold">Welcome to Ask Expert</h1>
            <p class="lead mt-3">
                A global knowledge-sharing platform connecting users with certified
                specialists to get expert solutions across multiple domains.
            </p>
            <button class="btn btn-dark btn-lg" data-toggle="modal" data-target="#userRegisterModal">
                <i class="fas fa-question-circle"></i> Ask a Question
            </button>
        </div>
    </div>

    <section class="container text-center my-5">
        <h2 class="font-weight-bold mb-3">About Us</h2>
        <p class="text-muted">
            Ask Expert is an educational web portal designed to help students,
            professionals, and visitors clarify their doubts through experienced
            specialists. Users can post questions, search existing solutions, and
            receive expert-rated answers efficiently.
        </p>
    </section>
""")


print("""
    <section class="container text-center my-5">
        <h2 class="justify-content-center font-weight-bold mb-4">Platform Features</h2>
        <div class="row text-center">
            <div class="col-md-3 mb-4">
                <div class="card shadow-sm h-100">
                    <div class="card-body">
                        <i class="fas fa-user-check fa-2x text-primary mb-3"></i>
                        <h5>Verified Experts</h5>
                        <p class="text-muted small">All specialists are verified to ensure trusted answers.</p>
                    </div>
                </div>
            </div>
    
            <div class="col-md-3 mb-4">
                <div class="card shadow-sm h-100">
                    <div class="card-body">
                        <i class="fas fa-bolt fa-2x text-success mb-3"></i>
                        <h5>Fast Responses</h5>
                        <p class="text-muted small">Quick expert solutions to save your time.</p>
                    </div>
                </div>
            </div>
    
            <div class="col-md-3 mb-4">
                <div class="card shadow-sm h-100">
                    <div class="card-body">
                        <i class="fas fa-lock fa-2x text-danger mb-3"></i>
                        <h5>Secure Platform</h5>
                        <p class="text-muted small">Your data and identity remain protected.</p>
                    </div>
                </div>
            </div>
    
            <div class="col-md-3 mb-4">
                <div class="card shadow-sm h-100">
                    <div class="card-body">
                        <i class="fas fa-globe fa-2x text-warning mb-3"></i>
                        <h5>Multi-Domain Help</h5>
                        <p class="text-muted small">Support across academic and professional domains.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>
    
    <!-- How It Works -->
    <section class="bg-light py-5">
        <div class="container text-center">
            <h2 class="font-weight-bold mb-4">How It Works</h2>
            <div class="row">
                <div class="col-md-4 mb-4">
                    <i class="fas fa-question-circle fa-2x text-primary mb-2"></i>
                    <h5>Ask a Question</h5>
                    <p class="text-muted small">Submit your doubt through the portal.</p>
                </div>
    
                <div class="col-md-4 mb-4">
                    <i class="fas fa-user-tie fa-2x text-success mb-2"></i>
                    <h5>Expert Review</h5>
                    <p class="text-muted small">Certified specialists analyze your question.</p>
                </div>
    
                <div class="col-md-4 mb-4">
                    <i class="fas fa-check-circle fa-2x text-danger mb-2"></i>
                    <h5>Get Solutions</h5>
                    <p class="text-muted small">Receive accurate and clear explanations.</p>
                </div>
            </div>
        </div>
    </section>
    """)
print("""
<!-- Why Choose Us -->
<section class="container text-center my-5">
   <h2 class="justify-content-center text-center font-weight-bold mb-4">Why Choose Ask Expert?</h2>
    <div class="row text-center">
        <div class="col-md-4 mb-4">
            <div class="card shadow-sm h-100">
                <div class="card-body">
                    <i class="fas fa-star fa-2x text-warning mb-3"></i>
                    <h5>Quality Answers</h5>
                    <p class="text-muted small">Every answer is reviewed to ensure clarity and accuracy.</p>
                </div>
            </div>
        </div>

        <div class="col-md-4 mb-4">
            <div class="card shadow-sm h-100">
                <div class="card-body">
                    <i class="fas fa-users fa-2x text-primary mb-3"></i>
                    <h5>Community Driven</h5>
                    <p class="text-muted small">A growing learning ecosystem powered by experts.</p>
                </div>
            </div>
        </div>

        <div class="col-md-4 mb-4">
            <div class="card shadow-sm h-100">
                <div class="card-body">
                    <i class="fas fa-clock fa-2x text-success mb-3"></i>
                    <h5>24/7 Access</h5>
                    <p class="text-muted small">Ask questions anytime from anywhere.</p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Learning Benefits -->
<section class="bg-light py-5">
    <div class="container text-center">
        <h2 class="font-weight-bold mb-4">Learning Benefits</h2>
        <div class="row">
            <div class="col-md-3 p-3">
                <i class="fas fa-brain fa-2x text-primary mb-2"></i>
                <p class="small">Deep conceptual understanding</p>
            </div>

            <div class="col-md-3 p-3">
                <i class="fas fa-graduation-cap fa-2x text-success mb-2"></i>
                <p class="small">Academic excellence support</p>
            </div>

            <div class="col-md-3 p-3">
                <i class="fas fa-lightbulb fa-2x text-warning mb-2"></i>
                <p class="small">Problem-solving skills</p>
            </div>

            <div class="col-md-3 p-3">
                <i class="fas fa-chart-line fa-2x text-danger mb-2"></i>
                <p class="small">Career knowledge growth</p>
            </div>
        </div>
    </div>
</section>

<!-- FAQ Section -->
<section class="container text-center my-5">
    <h2 class="text-left font-weight-bold mb-4">Frequently Asked Questions</h2>
    <div id="faqAccordion">

        <div class="card">
            <div class="card-header">
                <button class="btn btn-link" data-toggle="collapse" data-target="#faq1">
                    How do I ask a question?
                </button>
            </div>
            <div id="faq1" class="collapse show" data-parent="#faqAccordion">
                <div class="card-body text-muted small">
                    Register as a user and submit your question through the dashboard.
                </div>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <button class="btn btn-link collapsed" data-toggle="collapse" data-target="#faq2">
                    Are specialists verified?
                </button>
            </div>
            <div id="faq2" class="collapse" data-parent="#faqAccordion">
                <div class="card-body text-muted small">
                    Yes. Every specialist undergoes verification before answering.
                </div>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <button class="btn btn-link collapsed" data-toggle="collapse" data-target="#faq3">
                    Is the platform free to use?
                </button>
            </div>
            <div id="faq3" class="collapse" data-parent="#faqAccordion">
                <div class="card-body text-muted small">
                    Users can browse and ask questions without subscription fees.
                </div>
            </div>
        </div>

    </div>
</section>

<!-- Call To Action -->
<section class="bg-primary text-white text-center py-5">
    <div class="container">
        <h2 class="font-weight-bold mb-3">Ready to Get Expert Help?</h2>
        <p class="mb-4">Join thousands of learners solving their doubts today.</p>
        <button class="btn btn-dark btn-lg" data-toggle="modal" data-target="#userRegisterModal">
            Start Asking Now
        </button>
    </div>
</section>
""")


print(f"""
    <footer class="bg-dark text-white text-center py-4 mt-5">
        <p class="mb-1">&copy; {year} Ask Expert Portal | All Rights Reserved</p>
        <p class="small text-muted">Integrated Knowledge and Expert Support System</p>
    </footer>
    
    <!-- USER REGISTRATION MODAL -->
<div class="modal fade" id="userRegisterModal" tabindex="-1">
<div class="modal-dialog modal-lg modal-dialog-centered">
<div class="modal-content">

<div class="modal-header bg-dark text-white">
<h5 class="modal-title">
<i class="fas fa-user-plus"></i> User Registration
</h5>
<button type="button" class="close text-white" data-dismiss="modal">&times;</button>
</div>

<div class="modal-body">
<form name="reg" method="post" enctype="multipart/form-data" onsubmit="return validateForm()">

<!-- Name & Email -->
<div class="form-row">
<div class="form-group col-md-6">
<label>FULL NAME</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-user"></i></span></div>
<input type="text" name="name" class="form-control">
</div>
<small id="nameError" class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>EMAIL</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-envelope"></i></span></div>
<input type="email" name="email" class="form-control">
</div>
<small id="emailError" class="text-danger"></small>
</div>
</div>

<!-- Alt Email & Phone -->
<div class="form-row">
<div class="form-group col-md-6">
<label>ALT EMAIL</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-envelope-open"></i></span></div>
<input type="email" name="alt_email" class="form-control">
</div>
<small id="alt_emailError"class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>PHONE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-phone"></i></span></div>
<input type="tel" name="phone" class="form-control" oninput="this.value=this.value.replace(/[^0-9]/g,'')" maxlength="10">
</div>
<small id="phoneError" class="text-danger"></small>
</div>
</div>

<!-- Alt Phone & Gender -->
<div class="form-row">
<div class="form-group col-md-6">
<label>ALT PHONE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-phone-alt"></i></span></div>
<input type="tel" name="alt_phone" class="form-control" oninput="this.value=this.value.replace(/[^0-9]/g,'')" maxlength="10">
</div>
<small id="alt_phoneError" class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>GENDER</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-venus-mars"></i></span></div>
<select name="gender" class="form-control">
<option value="">---Select---</option>
<option>Male</option>
<option>Female</option>
</select>
</div>
<small id="genderError"class="text-danger"></small>
</div>
</div>

<!-- DOB & User Type -->
<div class="form-row">
<div class="form-group col-md-6">
<label>DOB</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-calendar-alt"></i></span></div>
<input type="date" name="dob" class="form-control" >
</div>
<small id="dobError"class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>USER TYPE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-users"></i></span></div>
<select name="user_type" class="form-control" onchange="toggleUserFields()">
<option value="">---Select---</option>
<option>Student</option>
<option>Working Professional</option>
</select>
</div>
<small id="user_typeError"class="text-danger"></small>
</div>
</div>

<!-- Student Fields -->
<div id="studentFields" style="display:none;">
<input type="text" name="college" class="form-control mb-2" placeholder="College">
<small id="collegeError"class="text-danger"></small>
<select name="course" class="form-control mb-2">
<option value="">---Select Course---</option>
<option>B.Sc</option>
<option>B.Com</option>
<option>B.A</option>
<option>BCA</option>
<option>BBA</option>
<option>B.E</option>
<option>B.Tech</option>
<option>M.Sc</option>
<option>M.Com</option>
<option>M.A</option>
<option>MCA</option>
<option>MBA</option>
<option>Others</option>
</select>
<small id="courseError"class="text-danger"></small>
<select name="year" class="form-control mb-2">
<option value="">---Select Pass Out Year---</option>

<script>
var currentYear = new Date().getFullYear();
for (var i = currentYear - 5; i < currentYear; i++) {{
    document.write("<option value='" + i + "'>" + i + "</option>");
}}
document.write("<option value='" + currentYear + "'>" + currentYear + "</option>");

for (var i = currentYear + 1; i <= currentYear + 5; i++) {{
    document.write("<option value='" + i + "'>" + i + "</option>");
}}
</script>
</select>
<small id="yearError"class="text-danger"></small>
<input type="file" name="student_proof" class="form-control mb-2">
<small id="student_proofError"class="text-danger"></small>
</div>

<!-- Working Fields -->
<div id="workingFields" style="display:none;">
<input type="text" name="company" class="form-control mb-2" placeholder="Company">
<small id="companyError"class="text-danger"></small>
<input type="text" name="job_role" class="form-control mb-2" placeholder="Role">
<small id="job_roleError"class="text-danger"></small>
<select name="experience" class="form-control mb-2">
<option value="">---Select Experience---</option>
<option>Fresher</option>
<option>0 - 1 Year</option>
<option>1 - 2 Years</option>
<option>2 - 3 Years</option>
<option>3 - 5 Years</option>
<option>5 - 7 Years</option>
<option>7 - 10 Years</option>
<option>10+ Years</option>
</select>
<small id="experienceError"class="text-danger"></small>
<input type="file" name="working_proof" class="form-control mb-2">
<small id="working_proofError"class="text-danger"></small>
</div>

<!-- Address Fields -->
<div class="form-row">
<div class="form-group col-md-6">
<label>STREET ADDRESS</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-road"></i></span></div>
<input type="text" name="street" class="form-control">
</div>
<small id="streetError"class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>CITY</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-city"></i></span></div>
<input type="text" name="city" class="form-control">
</div>
<small id="cityError"class="text-danger"></small>
</div>
</div>

<div class="form-row">
<div class="form-group col-md-6">
<label>STATE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-map"></i></span></div>
<input type="text" name="state" class="form-control">
</div>
<small id="stateError" class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>PINCODE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-mail-bulk"></i></span></div>
<input type="text" name="pincode" class="form-control" maxlength="6"
oninput="this.value=this.value.replace(/[^0-9]/g,'')">
</div>
<small id="pincodeError" class="text-danger"></small>
</div>
</div>

<!-- Profile & Password -->
<div class="form-row">
<div class="form-group col-md-6">
<label>PROFILE IMAGE</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-image"></i></span></div>
<input type="file" name="image" class="form-control">
</div>
<small id="profile_imageError"class="text-danger"></small>
</div>

<div class="form-group col-md-6">
<label>PASSWORD</label>
<div class="input-group">
<div class="input-group-prepend"><span class="input-group-text"><i class="fas fa-lock"></i></span></div>
<input type="password" name="password" class="form-control">
</div>
<small id="passwordError"class="text-danger"></small>
</div>
</div>

<button type="submit" name="submit" class="btn btn-primary btn-block">
Register
</button>

</form>
</div>
</div>
</div>
</div>

</body>
</html>
""")

name = form.getvalue("name")
email = form.getvalue("email")
alt_email = form.getvalue("alt_email")
phone = form.getvalue("phone")
alt_phone = form.getvalue("alt_phone")
gender = form.getvalue("gender")
dob = form.getvalue("dob")
user_type = form.getvalue("user_type")
college = form.getvalue("college")
course = form.getvalue("course")
year_study = form.getvalue("year")
company = form.getvalue("company")
job_role = form.getvalue("job_role")
experience = form.getvalue("experience")
street = form.getvalue("street")
city = form.getvalue("city")
state = form.getvalue("state")
pincode = form.getvalue("pincode")
password = form.getvalue("password")
Submit = form.getvalue("submit")

if Submit != None:

    image_name = ""
    if "image" in form:
        image = form["image"]
        if image.filename:
            image_name = os.path.basename(image.filename)
            open("images/" + image_name, "wb").write(image.file.read())

    student_proof_name = ""
    if "student_proof" in form:
        student_proof = form["student_proof"]
        if student_proof.filename:
            student_proof_name = os.path.basename(student_proof.filename)
            open("images/" + student_proof_name, "wb").write(student_proof.file.read())

    working_proof_name = ""
    if "working_proof" in form:
        working_proof = form["working_proof"]
        if working_proof.filename:
            working_proof_name = os.path.basename(working_proof.filename)
            open("images/" + working_proof_name, "wb").write(working_proof.file.read())

    # INSERT QUERY
    query = """INSERT INTO users 
    (name, email, alt_email, phone, alt_phone, gender, dob, user_type,
    college, course, year, student_proof, company, job_role, experience, working_proof,
    street, city, state, pincode, profile_image, password)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    values = (name, email, alt_email, phone, alt_phone, gender, dob, user_type,
              college, course, year_study, student_proof_name, company, job_role, experience, working_proof_name,
              street, city, state, pincode, image_name, password)

    cur.execute(query, values)
    con.commit()

    print("""
    <script>
    alert("User Registration Successful");
    window.location.href="User_Login.py";
    </script>
    """)
