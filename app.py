from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "ANTIPHA NT Bot is running!"

@app.route("/callback", methods=["GET", "POST"])
def callback():
    if request.method == "POST":
        data = request.get_json(silent=True)
        print("Zalo webhook:", data)
        return "OK", 200

    return "Callback OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
