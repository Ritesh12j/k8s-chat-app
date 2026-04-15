from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

messages = []

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        return redirect(url_for("chat", username=username))
    return render_template("login.html")

@app.route("/chat/<username>", methods=["GET", "POST"])
def chat(username):
    if request.method == "POST":
        msg = request.form["message"]
        messages.append((username, msg))
    return render_template("chat.html", username=username, messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)