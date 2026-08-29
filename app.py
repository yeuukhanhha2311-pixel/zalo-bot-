from flask import Flask, request
import secrets
import hashlib
import base64

app = Flask(__name__)

@app.route("/")
def home():
    return "ANTIPHA NT Bot is running!"

@app.route("/oauth")
def oauth():
    state = secrets.token_urlsafe(16)

    code_verifier = secrets.token_urlsafe(64)

    code_challenge = base64.urlsafe_b64encode(
        hashlib.sha256(code_verifier.encode()).digest()
    ).decode().replace("=", "")

    return {
        "state": state,
        "code_verifier": code_verifier,
        "code_challenge": code_challenge
    }

@app.route("/callback", methods=["GET", "POST"])
def callback():
    return "Callback OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
