from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DB setup
def init_db():
    conn = sqlite3.connect("lostfound.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                description TEXT,
                contact TEXT
            )""")
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn = sqlite3.connect("lostfound.db")
    c = conn.cursor()
    c.execute("SELECT * FROM items")
    items = c.fetchall()
    conn.close()
    return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    description = request.form["description"]
    contact = request.form["contact"]

    conn = sqlite3.connect("lostfound.db")
    c = conn.cursor()
    c.execute("INSERT INTO items (name, description, contact) VALUES (?, ?, ?)",
              (name, description, contact))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
