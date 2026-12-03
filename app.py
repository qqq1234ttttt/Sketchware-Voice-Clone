import os
from flask import Flask, jsonify

app = Flask(__name__)
current_index = 0

def load_all_tokens():
    tokens = []
    # HF_TOKEN_1 မှ HF_TOKEN_20 အထိ ရှိသမျှ Key များကို အလိုအလျောက် ရှာယူမည်
    for i in range(1, 200):
        val = os.environ.get(f"HF_TOKEN_{i}", "").strip()
        if val:
            tokens.append(val)
    return tokens

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "KMT Token Server is running"})

@app.route("/get-token", methods=["GET"])
def get_token():
    global current_index
    tokens = load_all_tokens()
    
    if not tokens:
        return jsonify({"error": "No tokens configured"}), 500
    
    selected_token = tokens[current_index % len(tokens)]
    current_index += 1
    
    return jsonify({
        "token": selected_token,
        "total_tokens": len(tokens)
    })

@app.route("/all-tokens", methods=["GET"])
def get_all_tokens():
    tokens = load_all_tokens()
    return jsonify({"tokens": tokens})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
