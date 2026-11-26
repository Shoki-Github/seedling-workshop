"""A minimal Flask web app. Run it, then open http://127.0.0.1:5000/ in your browser."""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Seedling Workshop</h1><p>Your first web app is running!</p>"


if __name__ == "__main__":
    app.run(debug=True)
