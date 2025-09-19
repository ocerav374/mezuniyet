from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/yararlar")
def yararlar():
    return render_template("yararlar.html")

@app.route("/zararlar")
def zararlar():
    return render_template("zararlar.html")

if __name__ == "__main__":
    app.run(debug=True)
