from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

model, cols, threshold, acc = pickle.load(open("model.pkl","rb"))

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/predict", methods=["POST"])
def predict():

    data=request.json

    row={c:0 for c in cols}

    for k,v in data.items():
        if k in row:
            row[k]=v

    df=pd.DataFrame([row])

    prob=model.predict_proba(df)[0][1]
    risk=int(prob*100)

    return jsonify({"risk":risk})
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

app.run(debug=True)