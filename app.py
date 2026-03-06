from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "CI/CD Automation Project Running"

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)