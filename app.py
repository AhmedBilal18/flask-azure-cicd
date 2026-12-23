from flask import Flask, jsonify, render_template

app = Flask(__name__)

VERSION = "2.0"

BOOKS = [
    {"title": "Clean Code", "author": "Robert C. Martin"},
    {"title": "Introduction to Algorithms", "author": "Cormen et al."},
    {"title": "Computer Networks", "author": "Andrew S. Tanenbaum"},
]


@app.route("/")
def home():
    return render_template("index.html", books=BOOKS, version=VERSION)


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    # Local testing only. On Azure, Gunicorn starts the app instead.
    app.run(debug=True)
