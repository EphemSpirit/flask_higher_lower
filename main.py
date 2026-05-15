from flask import Flask, render_template
import random

app = Flask(__name__)

target_number = random.randint(0, 9)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/<int:number>")
def guess(number: int):
    if number < target_number:
        return render_template("too_low.html", number=number)
    elif number > target_number:
        return render_template("too_high.html", number=number)
    else:
        return render_template("correct.html", number=number)



if __name__ == "__main__":
    app.run(debug=True)