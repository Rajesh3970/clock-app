from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

# Homepage route
@app.route("/")
def home():
    return "<h1>Clock App is running!</h1><p>Go to <a href='/time'>/time</a> to see the current time.</p>"

# Time API route
@app.route("/time")
def get_time():
    now = datetime.now().strftime("%H:%M:%S")
    return jsonify({"time": now})

if __name__ == "__main__":
    app.run(port=5001, debug=True)
