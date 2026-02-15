from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
def create_db():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        password TEXT
    )
    """)
    conn.commit()
    conn.close()

create_db()

@app.route("/", methods=["GET","POST"])
def home():
    show_images = False

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("students.db")
        c = conn.cursor()
        c.execute("INSERT INTO students (email,password) VALUES (?,?)", (email,password))
        conn.commit()
        conn.close()

        show_images = True

    return render_template("index.html", show_images=show_images)

@app.route("/captain")
def captain():
    conn = sqlite3.connect("students.db")
    c = conn.cursor()
    c.execute("SELECT email FROM students")
    data = c.fetchall()
    conn.close()

    return render_template("captain.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)