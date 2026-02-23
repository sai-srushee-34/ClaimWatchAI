from flask import Flask, render_template, request, redirect, jsonify, session
import sqlite3
import bcrypt
import pickle
import pandas as pd

app = Flask(__name__)
app.secret_key = "super_secret_key_123"


# ---------- LOAD ML MODEL ----------
model, cols, threshold, acc = pickle.load(open("model.pkl","rb"))


# ---------- CREATE DB IF NOT EXISTS ----------
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE,
        password BLOB
    )
    """)

    conn.commit()
    conn.close()

init_db()


# ======================================================
# LOGIN ROUTE
# ======================================================
@app.route("/", methods=["GET","POST"])
def login():

    if request.method=="POST":

        email=request.form.get("email")
        password=request.form.get("password")

        conn=sqlite3.connect("users.db")
        c=conn.cursor()

        user=c.execute(
            "SELECT password FROM users WHERE email=?",
            (email,)
        ).fetchone()

        conn.close()

        if user and bcrypt.checkpw(password.encode(), user[0]):
            session["user"]=email
            return redirect("/dashboard")

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ======================================================
# REGISTER ROUTE
# ======================================================
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method=="POST":

        email=request.form.get("email")
        password=request.form.get("password")

        hashed=bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        conn=sqlite3.connect("users.db")
        c=conn.cursor()

        try:
            c.execute(
                "INSERT INTO users(email,password) VALUES (?,?)",
                (email,hashed)
            )
            conn.commit()
        except:
            conn.close()
            return render_template("register.html", error="User already exists")

        conn.close()

        return redirect("/")

    return render_template("register.html")


# ======================================================
# DASHBOARD (PROTECTED)
# ======================================================
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("dashboard.html")


# ======================================================
# LOGOUT
# ======================================================
@app.route("/logout")
def logout():

    session.pop("user",None)
    return redirect("/")


# ======================================================
# FRAUD PREDICTION API
# ======================================================
@app.route("/predict", methods=["POST"])
def predict():

    if "user" not in session:
        return jsonify({"error":"not logged in"}),401

    data=request.json

    # ensure all columns exist
    row={c:0 for c in cols}

    for k,v in data.items():
        if k in row:
            row[k]=v

    df=pd.DataFrame([row])

    prob=model.predict_proba(df)[0][1]
    risk=int(prob*100)

    return jsonify({
        "risk":risk,
        "prob":float(prob),
        "accuracy":acc
    })
@app.route("/claims")
def claims():
    return "<h1>Claims Page Coming Soon</h1>"

@app.route("/analytics")
def analytics():
    return "<h1>Analytics Page Coming Soon</h1>"

@app.route("/reports")
def reports():
    return "<h1>Reports Page Coming Soon</h1>"

@app.route("/settings")
def settings():
    return "<h1>Settings Page Coming Soon</h1>"


# ======================================================
# RUN SERVER
# ======================================================
if __name__=="__main__":
    app.run(debug=True)