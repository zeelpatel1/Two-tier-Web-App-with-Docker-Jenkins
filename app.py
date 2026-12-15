from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root123",
    database="userdb",
    port=3306
)

cursor = db.cursor()

# Home page
@app.route("/")
def home():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    return render_template("index.html", users=users)

# Add user
@app.route("/add", methods=["POST"])
def add_user():
    name = request.form["name"]
    email = request.form["email"]

    cursor.execute(
        "INSERT INTO users (name, email) VALUES (%s, %s)",
        (name, email)
    )
    db.commit()

    return redirect("/")

# Delete user
@app.route("/delete/<int:user_id>")
def delete_user(user_id):
    cursor.execute(
        "DELETE FROM users WHERE id = %s",
        (user_id,)
    )
    db.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
