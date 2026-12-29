from flask import Flask, render_template, request
from password_checker import check_password
from llm_analyzer import analyze_password

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    ai_analysis = None

    if request.method == "POST":
        password = request.form.get("password", "")

        if password:
            result = check_password(password)
            ai_analysis = analyze_password(password)

    return render_template(
        "index.html",
        result=result,
        ai_analysis=ai_analysis
    )


if __name__ == "__main__":
    app.run(debug=True)