from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "CI/CD Automation Project Running"


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/version")
def version():
    return jsonify({"version": "1.0.0"})


@app.route("/status")
def status():
    return jsonify(
        {
            "service": "python-ci-cd-automation",
            "healthy": True,
        }
    )


@app.route("/ping")
def ping():
    return jsonify({"message": "pong"})


if __name__ == "__main__":
    app.run(debug=True)
