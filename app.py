import os
from flask import Flask, jsonify

app = Flask(__name__)

# Token ၆ ခုကို အလှည့်ကျ ပြောင်းပေးမည့် Index
current_index = 0

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "KMT Token Server is running"})

@app.route("/get-token", methods=["GET"])
def get_token():
    global current_index
    # Render Environment ထဲက HF_TOKENS ကို ဆွဲယူမည်
    raw_tokens = os.environ.get("HF_TOKENS", "")
    tokens = [t.strip() for t in raw_tokens.split(",") if t.strip()]
    
    if not tokens:
        return jsonify({"error": "No tokens configured"}), 500
    
    # လက်ရှိအလှည့်ကျ Token ကို ရွေးမည်
    selected_token = tokens[current_index % len(tokens)]
    current_index += 1
    
    return jsonify({
        "token": selected_token,
        "total_tokens": len(tokens)
    })

@app.route("/all-tokens", methods=["GET"])
def get_all_tokens():
    # App ထဲမှာ Token ၆ ခုလုံးကို တစ်ခါတည်း ယူသုံးချင်ရင် ဒီ Link ကို ခေါ်ပါ
    raw_tokens = os.environ.get("HF_TOKENS", "")
    tokens = [t.strip() for t in raw_tokens.split(",") if t.strip()]
    return jsonify({"tokens": tokens})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
