from flask import Flask , render_template , request , redirect
from flask_wtf import FlaskForm 
from flask_bootstrap import Bootstrap5
from wtforms import StringField , PasswordField , SubmitField 
from wtforms.validators import Email , DataRequired ,Length
import requests 
import os 
from dotenv import load_dotenv
import smtplib 

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET")

bootstrap = Bootstrap5(app)

class MyForm(FlaskForm):
    email = StringField(label='Email:',validators=[DataRequired(),Email()])
    password = PasswordField(label='Password :' , validators=[DataRequired(),Length(min=8)])
    submit = SubmitField("Login")

my_email = os.getenv("EMAIL")
password = os.getenv("PASS")

@app.route("/")
def home():
    url="https://api.npoint.io/66df3de4201175fe2982"
    response = requests.get(url).json()
    return render_template("index.html",all_post=response)

@app.route("/index/about")
def about():
    return render_template("about.html")

@app.route("/post/<int:post_id>")
def show_post(post_id):
    requested_post = None

    url="https://api.npoint.io/66df3de4201175fe2982"
    all_post = requests.get(url).json()

    for post in all_post :
        if post["id"] == post_id : 
            requested_post = post
            break 
    return render_template("post.html", post = requested_post )

@app.route("/index/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        message = request.form["message"]

        with smtplib.SMTP("smtp.gmail.com" , 587 ) as connection : 
            connection.starttls()
            connection.login(my_email,password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=email,
                msg=f"Subject: New Contact Form Message\n\n"\
    f"Name: {name}\n"\
    f"Email: {email}\n"\
    f"Phone: {phone}\n"\
    f"Message: {message}"
        )

    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)