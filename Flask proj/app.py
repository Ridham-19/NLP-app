from flask import Flask, render_template, request
from db import Database
from api import NLPAPI
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

dbo = Database()

api = NLPAPI()

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/perform_registration", methods=["POST"])
def perform_registration():
    username = request.form.get("username")
    email = request.form.get("email")
    password = request.form.get("password")

    response = dbo.insert(username, email, password)

    if response:
        return render_template("login.html",message="Thank you for registering. Please login to continue.")
    else:
        return render_template("register.html",error="Registration failed. Email already exists.")

@app.route("/perform_login", methods=["POST"])
def perform_login():
    email = request.form.get("email")
    password = request.form.get("password")
    response = dbo.search(email, password)
    if response:
        return render_template("dashboard.html",username=response,message="Login successful.")
    else:
        return render_template("login.html",error="Login failed. Please try again.")

@app.route("/ner")
def ner():
    return render_template("ner.html")

@app.route("/sentiment")
def sentiment():
    return render_template("sentiment.html")

@app.route("/abuse")
def abuse():
    return render_template("abuse.html")

@app.route("/perform_ner",methods=["POST"])
def perform_ner():
    text = request.form.get("ner_text")
    response = api.ner(text)
    if response:
        return render_template("ner.html",response=response)
    else :
        return render_template("ner.html",error="NER failed. Please try again.")

@app.route("/perform_sentiment",methods=["POST"])
def perform_sentiment():
    text = request.form.get("sentiment_text")
    response = api.sentiment(text)
    if response:
        return render_template("sentiment.html",response=response)
    else :
        return render_template("sentiment.html",error="Sentiment failed. Please try again.")

@app.route("/perform_abuse",methods=["POST"])
def perform_abuse():
    text = request.form.get("abuse_text")
    response = api.abuse(text)
    if response:
        return render_template("abuse.html",response=response)
    else :
        return render_template("abuse.html",error="Abuse failed. Please try again.")



app.run(debug=True)
