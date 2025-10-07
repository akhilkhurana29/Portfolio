from flask import Flask, render_template, request, redirect, url_for, flash
# from flask_mail import Mail, Message
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
# app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USE_TLS']= True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')

# mail=Mail(app)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/submit", methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        data = request.form
        form_data = data.to_dict()
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
                connection.sendmail(
                    from_addr=app.config['MAIL_USERNAME'],
                    to_addrs="akhilkhurana.29@gmail.com",
                    msg = f"Subject:{form_data['subject']}\n\n{form_data['message']}"
                )
                flash("Your message has been sent. Thank you!", "success")
        except Exception as e:
            flash(f"Error: {e}", "error")
        
            


        # if not form_data.get("name") or not form_data.get("email") or not form_data.get("subject") or not form_data.get("message"):
        #     flash("All fields are required!", "error")
        # try:
        #     msg = Message("Portfolio Mail!!!!",
        #                   sender=app.config['MAIL_USERNAME'],
        #                   recipients=['akhilkhurana.29@gmail.com'])
        #     msg.body = f"Message:\n {form_data['message']}"
        #     mail.send(msg)
        #     flash("Your message has been sent. Thank you!", "success")
        # except Exception as e:
        #     flash(f"Error: {e}", "error")
    return redirect(url_for('hello_world'))


if __name__ == "__main__":
    app.run(debug=True)