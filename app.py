from flask import Flask, render_template, request
import random
import smtplib
from email.message import EmailMessage
import mysql.connector

app = Flask(__name__)

generated_otp = ""

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="flask_login"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template("login.html")

@app.route('/send_otp', methods=['POST'])
def send_otp():

    global generated_otp

    email = request.form['email']
    password = request.form['password']

    query = "SELECT * FROM users WHERE email=%s AND password=%s"

    values = (email, password)

    cursor.execute(query, values)

    user = cursor.fetchone()

    if user:

        generated_otp = str(random.randint(1000, 9999))

        sender = "your_@gmail.com"
        app_password = "your_app_password" 

        msg = EmailMessage()

        msg['Subject'] = "OTP Verification"
        msg['From'] = sender
        msg['To'] = email

        msg.set_content("Your OTP is : " + generated_otp)

        server = smtplib.SMTP('smtp.gmail.com', 587)

        server.starttls()

        server.login(sender, app_password)

        server.send_message(msg)

        server.quit()

        return render_template("otp.html")

    else:
        return render_template("invalid_login.html")

@app.route('/verify_otp', methods=['POST'])
def verify_otp():
    
    user_otp = request.form['otp']

    if user_otp == generated_otp:
        return render_template('success.html')
    else:
        return render_template("invalid_otp.html")

if __name__ == "__main__":
    app.run(debug=True)