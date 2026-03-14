from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = "supersecretkey"

users = {
    "admin": "12345"
}

@app.route("/")
def home():
    if "user" in session:
        return f"Welcome {session['user']} 🔥"
    return "Welcome to my khatarnak Python website 😎"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            session["user"] = username
            return redirect(url_for("dashboard"))

        return "Login Failed ❌"

    return """
    <form method="post">
        <input name="username" placeholder="Username">
        <input name="password" type="password" placeholder="Password">
        <button type="submit">Login</button>
    </form>
    """

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return "🔥 Secret Dashboard"
    return redirect(url_for("login"))

@app.route("/api/data")
def api_data():
    return jsonify({
        "status": "success",
        "message": "Khatarnak API working!",
        "data": [1,2,3,4]
    })

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)