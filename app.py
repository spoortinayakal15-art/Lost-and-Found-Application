from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

items = []

@app.route("/")
def home():
    return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add_item():
    item = {
        "name": request.form["name"],
        "category": request.form["category"],
        "description": request.form["description"],
        "location": request.form["location"],
        "status": request.form["status"]
    }
    items.append(item)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
    