#!C:/Users/hp/AppData/Local/Programs/Python/Python311/python.exe
print("Content-type: text/html\r\n\r\n")

import cgi, cgitb, pymysql, os, datetime

cgitb.enable()
year = datetime.datetime.now().year

# Database connection
con = pymysql.connect(host="localhost", user="root", password="", database="askexpert")
cur = con.cursor()

form = cgi.FieldStorage()

cur.execute("SELECT category_id, category_name FROM categories")
categories = cur.fetchall()

print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@4.6.2/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.4/css/all.min.css">

<script>
function validateForm() {{
    var form = document.forms["reg"];
    var valid = true;
    document.querySelectorAll("small").forEach(e => e.innerHTML = "");

    var emailPattern = /^[^ ]+@[^ ]+\\.[a-z]{{2,3}}$/;
    var phonePattern = /^[6-9]\\d{{9}}$/;

    if(form["name"].value.trim() == "") {{
        document.getElementById("nameErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["email"].value.trim() == "") {{
        document.getElementById("emailErr").innerHTML = "Please fill the Details";
        valid = false;
    }} else if(!emailPattern.test(form["email"].value)) {{
        document.getElementById("emailErr").innerHTML = "Invalid email";
        valid = false;
    }}

    if(form["alt_email"].value.trim() != "" && !emailPattern.test(form["alt_email"].value)) {{
        document.getElementById("alt_emailErr").innerHTML = "Invalid alternate email";
        valid = false;
    }}

    if(form["phone"].value.trim() == "") {{
        document.getElementById("phoneErr").innerHTML = "Please fill the Details";
        valid = false;
    }} else if(!phonePattern.test(form["phone"].value)) {{
        document.getElementById("phoneErr").innerHTML = "Invalid phone";
        valid = false;
    }}

    if(form["alt_phone"].value.trim() != "" && !phonePattern.test(form["alt_phone"].value)) {{
        document.getElementById("alt_phoneErr").innerHTML = "Invalid alternate phone";
        valid = false;
    }}

    if(form["date"].value == "") {{
        document.getElementById("dobErr").innerHTML = "Please fill the Details";
        valid = false;
    }} else {{
        var today = new Date();
        var birthDate = new Date(form["date"].value);
        var age = today.getFullYear() - birthDate.getFullYear();
        if(age < 18) {{
            document.getElementById("dobErr").innerHTML = "Must be 18+";
            valid = false;
        }}
    }}

    if(form["qualification"].value.trim() == "") {{
        document.getElementById("qualErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["college"].value.trim() == "") {{
        document.getElementById("collegeErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["category_id"].value == "") {{
        document.getElementById("catErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["street"].value.trim() == "") {{
        document.getElementById("streetErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["city"].value.trim() == "") {{
        document.getElementById("cityErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["state"].value.trim() == "") {{
        document.getElementById("stateErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["pincode"].value.trim() == "") {{
        document.getElementById("pinErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["image"].value == "") {{
        document.getElementById("imgErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    if(form["work_image"].value == "") {{
        document.getElementById("workErr").innerHTML = "Please fill the Details";
        valid = false;
    }}

    return valid;
}}
</script>
</head>

<body class="bg-light">
<div class="container py-5">
    <div class="row justify-content-center">
        <div class="col-lg-8">
            <div class="text-center mb-4">
                <h2 class="font-weight-bold text-dark"><i class="fas fa-user-graduate text-success"></i> ASK EXPERT</h2>
                <p class="text-muted small text-uppercase font-weight-bold">Specialist Registration Form</p>
            </div>

            <div class="card border-0 shadow-lg rounded-lg">
                <div class="card-header bg-success text-white text-center py-3">
                    <h4 class="mb-0 font-weight-bold">Expert Registration</h4>
                </div>

                <div class="card-body p-4 p-md-5">
                    <form name="reg" method="post" enctype="multipart/form-data" onsubmit="return validateForm()">
                        <div id="errorBox" class="alert alert-danger" style="display:none;"></div>
                        <div class="row">
                            <div class="col-md-6">

                                <!-- FULL NAME -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">FULL NAME</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-user text-success"></i></span></div>
                                        <input type="text" name="name" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="nameErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- EMAIL -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">EMAIL ADDRESS</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-envelope text-success"></i></span></div>
                                        <input type="email" name="email" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="emailErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- ALT EMAIL -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">ALTERNATE EMAIL</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-envelope-open text-success"></i></span></div>
                                        <input type="email" name="alt_email" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="alt_emailErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- PHONE -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">PHONE NUMBER</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-phone text-success"></i></span></div>
                                        <input type="tel" name="phone" class="form-control border-left-0" oninput="this.value=this.value.replace(/[^0-9]/g,'')" maxlength="10">
                                        </div>
                                        <div>
                                        <small id="phoneErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- ALT PHONE -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">ALTERNATE PHONE</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-phone-alt text-success"></i></span></div>
                                        <input type="tel" name="alt_phone" class="form-control border-left-0" oninput="this.value=this.value.replace(/[^0-9]/g,'')" maxlength="10">
                                        </div>
                                        <div>
                                        <small id="alt_phoneErr" class="text-danger"></small>
                                    </div>
                                </div>
                                
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">DATE OF BIRTH</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend">
                                            <span class="input-group-text bg-white border-right-0"><i class="fas fa-calendar-alt text-success"></i></span>
                                        </div>
                                        <input type="date" name="date" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="dobErr" class="text-danger"></small>
                                    </div>
                                </div>
                                
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">CITY</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-city text-success"></i></span></div>
                                        <input type="text" name="city" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="cityErr" class="text-danger"></small>
                                    </div>
                                </div>
                                
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">PINCODE</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-mail-bulk text-success"></i></span></div>
                                        <input type="text" name="pincode" class="form-control" maxlength="6"
oninput="this.value=this.value.replace(/[^0-9]/g,'')">
                                        </div>
                                        <div>
                                        <small id="pinErr" class="text-danger"></small>
                                    </div>
                                </div>

                            </div>

                            <div class="col-md-6">

                                <!-- QUALIFICATION -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">QUALIFICATION</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-medal text-success"></i></span></div>
                                        <select name="qualification" class="form-control border-left-0">
                                            <option value="">-- Select Qualification --</option>
                                            <option>B.E / B.Tech</option>
                                            <option>B.Sc</option>
                                            <option>BCA</option>
                                            <option>B.Com</option>
                                            <option>BA</option>
                                            <option>M.E / M.Tech</option>
                                            <option>M.Sc</option>
                                            <option>MCA</option>
                                            <option>MBA</option>
                                            <option>Ph.D</option>
                                            <option>Diploma</option>
                                            <option>Other</option>
                                        </select>
                                        </div>
                                        <div>
                                        <small id="qualErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- COLLEGE -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">COLLEGE / UNIVERSITY</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-university text-success"></i></span></div>
                                        <input type="text" name="college" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="collegeErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- CATEGORY -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">SPECIALIZATION CATEGORY</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend">
                                            <span class="input-group-text bg-white border-right-0"><i class="fas fa-list text-success"></i></span>
                                        </div>
                                        <select name="category_id" class="form-control border-left-0">
                                            <option value="">-- Select Category --</option>
                                            <option value="1">Computer Science</option>
                                            <option value="2">Information Technology</option>
                                            <option value="3">Software Engineering</option>
                                            <option value="4">Data Science</option>
                                            <option value="5">Artificial Intelligence</option>
                                            <option value="6">Machine Learning</option>
                                            <option value="7">Cyber Security</option>
                                            <option value="8">Cloud Computing</option>
                                            <option value="9">Web Development</option>
                                            <option value="10">Mobile App Development</option>
                                            <option value="11">Mathematics</option>
                                            <option value="12">Statistics</option>
                                            <option value="13">Physics</option>
                                            <option value="14">Chemistry</option>
                                            <option value="15">Biology</option>
                                            <option value="16">Biotechnology</option>
                                            <option value="17">Environmental Science</option>
                                            <option value="18">Microbiology</option>
                                            <option value="19">Civil Engineering</option>
                                            <option value="20">Mechanical Engineering</option>
                                            <option value="21">Electrical Engineering</option>
                                            <option value="22">Electronics & Communication</option>
                                            <option value="23">Mechatronics</option>
                                            <option value="24">Chemical Engineering</option>
                                            <option value="25">Biomedical Engineering</option>
                                        </select>
                                    </div>
                                    <small id="catErr" class="text-danger"></small>
                                </div>

                                <!-- PROFILE IMAGE -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">PROFILE IMAGE</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-image text-success"></i></span></div>
                                        <input type="file" name="image" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="imgErr" class="text-danger"></small>
                                    </div>
                                </div>

                                <!-- WORK ID -->
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">WORK ID (PROOF)</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-id-badge text-success"></i></span></div>
                                        <input type="file" name="work_image" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="workErr" class="text-danger"></small>
                                    </div>
                                </div>
                                
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">STREET ADDRESS</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend">
                                            <span class="input-group-text bg-white border-right-0"><i class="fas fa-road text-success"></i></span>
                                        </div>
                                        <input type="text" name="street" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="streetErr" class="text-danger"></small>
                                    </div>
                                </div>
                                
                                <div class="form-group">
                                    <label class="font-weight-bold text-secondary small">STATE</label>
                                    <div class="input-group shadow-sm">
                                        <div class="input-group-prepend"><span class="input-group-text bg-white border-right-0"><i class="fas fa-map text-success"></i></span></div>
                                        <input type="text" name="state" class="form-control border-left-0">
                                        </div>
                                        <div>
                                        <small id="stateErr" class="text-danger"></small>
                                    </div>
                                </div>

                            </div>
                        </div>

                        <div class="text-center mt-4">
                            <input type="submit" name="submit" value="Specialist Register" class="btn btn-success btn-lg px-5 shadow-sm font-weight-bold">
                            <p class="mt-3 small text-muted">Already registered? <a href="Specialist_Login.py" class="text-success font-weight-bold">Login here</a></p>
                        </div>
                    </form>
                </div>
            </div>
<p class="text-center text-muted mt-4 small">&copy; <span id="year">{year}</span> Ask Expert Portal | All Rights Reserved</p>
<script>
document.getElementById("year").innerHTML = new Date().getFullYear();
</script>

</body>
</html>
""")

Name = form.getvalue("name")
Email = form.getvalue("email")
Phone = form.getvalue("phone")
Alt_Email = form.getvalue("alt_email")
Alt_Phone = form.getvalue("alt_phone")
Category_id = form.getvalue("category_id")
Qualification = form.getvalue("qualification")
Date = form.getvalue("date")
Street = form.getvalue("street")
City = form.getvalue("city")
State = form.getvalue("state")
Pincode = form.getvalue("pincode")
College = form.getvalue("college")
Submit = form.getvalue("submit")

if Submit != None:
        if "image" in form:
            p_img = form["image"]
            if p_img.filename:
                p_fn = os.path.basename(p_img.filename)
                open("images/" + p_fn, "wb").write(p_img.file.read())

        if "work_image" in form:
            w_img = form["work_image"]
            if w_img.filename:
                w_fn = os.path.basename(w_img.filename)
                open("images/" + w_fn, "wb").write(w_img.file.read())

        cur.execute("""INSERT INTO specialists 
        (name, email, alt_email, phone, alt_phone, category_id, qualification, date_of_birth, street, city, state, pincode, college_university, profile_image, work_id) 
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (Name, Email, Alt_Email, Phone, Alt_Phone, Category_id, Qualification, Date, Street, City, State, Pincode, College, p_fn, w_fn))

        con.commit()

        print("""
        <script>
        alert("Specialist Registration Successful and Admin will Approve You Soon");
        window.location="Home_Page.py";
        </script>
        """)