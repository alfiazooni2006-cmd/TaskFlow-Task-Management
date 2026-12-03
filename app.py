from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3, os
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")
DB_PATH = os.path.join(os.path.dirname(__file__), "tasks.db")

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL)""")
        con.execute("""CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            due_date TEXT DEFAULT '',
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id))""")

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not session.get("user_id"):
            if request.path.startswith("/api/"):
                return jsonify({"error":"Authentication required"}), 401
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper

@app.route("/")
def home():
    if not session.get("user_id"): return redirect(url_for("login"))
    return render_template("index.html", username=session.get("username"))

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        username=request.form.get("username","").strip()
        password=request.form.get("password","")
        if len(username)<3 or len(password)<6:
            flash("Username must be 3+ characters and password 6+ characters.")
            return render_template("auth.html", mode="register")
        try:
            with db() as con:
                con.execute("INSERT INTO users(username,password_hash) VALUES(?,?)",
                            (username,generate_password_hash(password)))
            flash("Account created. Please sign in.")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That username is already taken.")
    return render_template("auth.html", mode="register")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        username=request.form.get("username","").strip()
        password=request.form.get("password","")
        with db() as con:
            user=con.execute("SELECT * FROM users WHERE username=?",(username,)).fetchone()
        if user and check_password_hash(user["password_hash"],password):
            session.clear()
            session["user_id"]=user["id"]; session["username"]=user["username"]
            return redirect(url_for("home"))
        flash("Invalid username or password.")
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/api/tasks", methods=["GET","POST"])
@login_required
def tasks_api():
    uid=session["user_id"]
    if request.method=="GET":
        with db() as con:
            rows=con.execute("SELECT * FROM tasks WHERE user_id=? ORDER BY id DESC",(uid,)).fetchall()
        return jsonify([dict(r) for r in rows])
    data=request.get_json(silent=True) or request.form
    title=str(data.get("title","")).strip()
    if not title: return jsonify({"error":"Task title is required"}),400
    desc=str(data.get("description","")).strip()
    due=str(data.get("due_date","")).strip()
    priority=data.get("priority","Medium")
    if priority not in ("Low","Medium","High"): priority="Medium"
    with db() as con:
        cur=con.execute("INSERT INTO tasks(user_id,title,description,due_date,priority) VALUES(?,?,?,?,?)",
                        (uid,title,desc,due,priority))
        row=con.execute("SELECT * FROM tasks WHERE id=?",(cur.lastrowid,)).fetchone()
    return jsonify(dict(row)),201

@app.route("/api/tasks/<int:task_id>", methods=["GET","PUT","DELETE"])
@login_required
def task_api(task_id):
    uid=session["user_id"]
    with db() as con:
        row=con.execute("SELECT * FROM tasks WHERE id=? AND user_id=?",(task_id,uid)).fetchone()
        if not row: return jsonify({"error":"Task not found"}),404
        if request.method=="GET": return jsonify(dict(row))
        if request.method=="DELETE":
            con.execute("DELETE FROM tasks WHERE id=? AND user_id=?",(task_id,uid))
            return jsonify({"message":"Task deleted"})
        data=request.get_json(silent=True) or {}
        title=str(data.get("title",row["title"])).strip()
        if not title: return jsonify({"error":"Task title is required"}),400
        status=data.get("status",row["status"])
        priority=data.get("priority",row["priority"])
        if status not in ("Pending","In Progress","Completed"): status=row["status"]
        if priority not in ("Low","Medium","High"): priority=row["priority"]
        con.execute("""UPDATE tasks SET title=?,description=?,due_date=?,priority=?,status=?
                    WHERE id=? AND user_id=?""",
                    (title,str(data.get("description",row["description"])),
                     str(data.get("due_date",row["due_date"])),priority,status,task_id,uid))
        updated=con.execute("SELECT * FROM tasks WHERE id=?",(task_id,)).fetchone()
    return jsonify(dict(updated))

@app.route("/api/health")
def health(): return jsonify({"status":"ok","application":"Task Management Application"})

init_db()
if __name__=="__main__":
    app.run(debug=True)
