from flask import Flask,request,render_template,redirect
app = Flask(__name__)
database = dict()
@app.route("/")
def index():
    return render_template("index.html")
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in database:
            if password == database[username]["password"]:
                return redirect("/accaunt")
    return render_template("login.html")
@app.route("/register",methods = ["GET","POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = {
            "username":username,
            "password":password
        }
        database[username] = user
    return render_template("register.html")
@app.route("/accaunt",methods = ["GET","POST"])
def account():
    return render_template("accaunt.html")
app.run(debug=True)