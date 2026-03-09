from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    grade = None
    average = None

    if request.method == "POST":
        m1 = int(request.form["m1"])
        m2 = int(request.form["m2"])
        m3 = int(request.form["m3"])
        m4 = int(request.form["m4"])
        m5 = int(request.form["m5"])

        average = (m1 + m2 + m3 + m4 + m5) / 5

        if average >= 90:
            grade = "A"
        elif average >= 80:
            grade = "B"
        elif average >= 70:
            grade = "C"
        elif average >= 60:
            grade = "D"
        else:
            grade = "F"

    return render_template("index.html", grade=grade, average=average)

if __name__ == "__main__":
    app.run(debug=True)