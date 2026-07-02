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

<script>
function validateForm() {
    var form = document.forms["reg"];
    var valid = true;

    // Clear all errors
    document.querySelectorAll("small").forEach(e => e.innerHTML = "");

    var emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,3}$/;
    var phonePattern = /^[6-9]\d{9}$/;
    var user_type = form["user_type"].value;

    if(form["name"].value.trim() == "") {
        document.getElementById("nameError").innerHTML = "Please fill the Details";
        valid = false;
    }

    if(form["email"].value.trim() == "") {
        document.getElementById("emailError").innerHTML = "Please fill the Details";
        valid = false;
    } else if(!emailPattern.test(form["email"].value)) {
        document.getElementById("emailError").innerHTML = "Invalid email";
        valid = false;
    }

    if(form["alt_email"].value.trim() != "" && !emailPattern.test(form["alt_email"].value)) {
        document.getElementById("alt_emailError").innerHTML = "Invalid alternate email";
        valid = false;
    }

    if(form["phone"].value.trim() == "") {
        document.getElementById("phoneError").innerHTML = "Please fill the Details";
        valid = false;
    } else if(!phonePattern.test(form["phone"].value)) {
        document.getElementById("phoneError").innerHTML = "Invalid phone";
        valid = false;
    }

    if(form["alt_phone"].value.trim() != "" && !phonePattern.test(form["alt_phone"].value)) {
        document.getElementById("alt_phoneError").innerHTML = "Invalid alternate phone";
        valid = false;
    }

    if(form["dob"].value == "") {
        document.getElementById("dobError").innerHTML = "Please fill the Details";
        valid = false;
    } else {
        var today = new Date();
        var birthDate = new Date(form["dob"].value);
        var age = today.getFullYear() - birthDate.getFullYear();
        var m = today.getMonth() - birthDate.getMonth();
        if (m < 0 || (m === 0 && today.getDate() < birthDate.getDate())) {
            age--;
        }
        if(age < 18) {
            document.getElementById("dobError").innerHTML = "Must be 18+";
            valid = false;
        }
    }

    if(form["user_type"].value == "") {
        document.getElementById("user_typeError").innerHTML = "Select user type";
        valid = false;
    }

    if(user_type == "Student") {
        if(form["college"].value == "") {
            document.getElementById("collegeError").innerHTML = "College is required";
            valid = false;
        }
        if(form["course"].value == "") {
            document.getElementById("courseError").innerHTML = "Course is required";
            valid = false;
        }
        if(form["year"].value == "") {
            document.getElementById("yearError").innerHTML = "Year is required";
            valid = false;
        }
        if(form["student_proof"].value == "") {
            document.getElementById("student_proofError").innerHTML = "Upload proof";
            valid = false;
        }
    }

    if(user_type == "Working Professional") {
        if(form["company"].value == "") {
            document.getElementById("companyError").innerHTML = "Company is required";
            valid = false;
        }
        if(form["job_role"].value == "") {
            document.getElementById("job_roleError").innerHTML = "Job role required";
            valid = false;
        }
        if(form["experience"].value == "") {
            document.getElementById("experienceError").innerHTML = "Experience required";
            valid = false;
        }
        if(form["working_proof"].value == "") {
            document.getElementById("working_proofError").innerHTML = "Upload proof";
            valid = false;
        }
    }

    if(form["street"].value == "") {
        document.getElementById("streetError").innerHTML = "Street required";
        valid = false;
    }

    if(form["city"].value == "") {
        document.getElementById("cityError").innerHTML = "City required";
        valid = false;
    }

    if(form["state"].value == "") {
        document.getElementById("stateError").innerHTML = "State required";
        valid = false;
    }

    if(form["pincode"].value == "") {
        document.getElementById("pincodeError").innerHTML = "Please fill the Details";
        valid = false;
    } else if(!/^\d{6}$/.test(form["pincode"].value)) {
        document.getElementById("pincodeError").innerHTML = "Invalid pincode";
        valid = false;
    }

    if(form["image"].value == "") {
        document.getElementById("profile_imageError").innerHTML = "Upload image";
        valid = false;
    }

    if(form["password"].value == "") {
        document.getElementById("passwordError").innerHTML = "Please fill the Details";
        valid = false;
    }
    
    if(form["gender"].value == "") {
        document.getElementById("genderError").innerHTML = "Please fill the Details";
        valid = false;
    }

    return valid;
}
</script>

<script>
function toggleUserFields() {
    var userType = document.forms["reg"]["user_type"].value;

    document.getElementById("studentFields").style.display =
        (userType === "Student") ? "block" : "none";

    document.getElementById("workingFields").style.display =
        (userType === "Working Professional") ? "block" : "none";
}
</script>
</head>
""")

print(f"""
<body class="bg-light">
<div class="container py-5">
<div class="row justify-content-center align-items-center" style="min-height:90vh;">
<div class="col-lg-8">

<div class="text-center mb-4">
<h2 class="font-weight-bold text-dark">
<i class="fas fa-user-plus text-primary"></i> ASK EXPERT
</h2>
<p class="text-muted small text-uppercase font-weight-bold">Create User Account</p>
</div>

<div class="card shadow-lg border-0">
<div class="card-header bg-dark text-white text-center">
<h4><i class="fas fa-user-edit"></i> User Registration</h4>
</div>

<div class="card-body">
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

<div class="text-center mt-4">
<input type="submit" name="submit" value="Register" class="btn btn-primary btn-lg btn-block">
</div>

</form>

</div>
</div>

<p class="text-center text-muted mt-4 small">
&copy; {year} Ask Expert Portal | All Rights Reserved
</p>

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
