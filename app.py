from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    ticket = None

    if request.method == "POST":

        name = request.form["name"]
        route = request.form["route"]
        seat = request.form["seat"]
        date = request.form["date"]

        ticket = {
            "name": name,
            "route": route,
            "seat": seat,
            "date": date
        }

    return render_template("index.html", ticket=ticket)

if __name__ == "__main__":
    app.run(debug=True)