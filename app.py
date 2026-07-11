from flask import Flask, request, jsonify

app = Flask(__name__)

matches = {
    "cricket": "Cricket Final - 5 PM",
    "football": "Football League - 7 PM",
    "basketball": "Basketball Championship - 4 PM"
}

@app.route("/")
def home():
    return "Smart Stadium AI Assistant"

@app.route("/assistant", methods=["POST"])
def assistant():
    query = request.json.get("query", "").lower()

    if "match" in query:
        return jsonify(matches)

    elif "parking" in query:
        return jsonify({
            "A": "Available",
            "B": "Full",
            "C": "Available"
        })

    return jsonify({
        "response": "Ask about matches or parking."
    })

if __name__ == "__main__":
    app.run(debug=True)