from flask import Flask, render_template, redirect, url_for
import subprocess
import sys

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start_flowchart():
    # Start main.py in a new process
    subprocess.Popen([sys.executable, "main.py"])
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=False)
