
from flask import Flask, render_template, request

app = Flask(__name__)

def check_password(password):

    if len(password) < 8:
        return "Password must be 8 characters or more"

    if not any(c.islower() for c in password):
        return "Small letter is missing"

    if not any(c.isupper() for c in password):
        return "Capital letter is missing"

    if not any(c.isdigit() for c in password):
        return "Number is missing"

    if not any(not c.isalnum() for c in password):
        return "Special character is missing"

    return "Strong password"


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":
        password = request.form.get("password", "")
        result = check_password(password)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
