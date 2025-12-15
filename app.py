from flask import Flask, render_template, request, jsonify
import json
import requests

app = Flask(__name__)

with open("schemes.json") as f:
    schemes = json.load(f)

ERNIE_API_KEY = "YOUR_ERNIE_API_KEY"

def ask_ernie(user_query):
    # Placeholder ERNIE API call
    response = {
        "answer": f"Based on your question, here is simplified information: {user_query}"
    }
    return response["answer"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_query = request.json["message"]
    ernie_response = ask_ernie(user_query)
    return jsonify({"reply": ernie_response})

if __name__ == "__main__":
    app.run(debug=True)
