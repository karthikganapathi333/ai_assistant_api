from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "AI Assistant API is running 🚀"})

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").lower()

    # --- Construction Intelligence Section ---
    if not user_message.strip():
        return jsonify({"reply": "Please type something to start chatting!"})

    # Simple keyword-based AI replies (mock AI brain)
    if "steel" in user_message:
        reply = "🧱 The average cost of steel is around ₹65–₹75 per kg, depending on grade and market."
    elif "cement" in user_message:
        reply = "🏗️ The current cement price is approximately ₹360–₹420 per 50kg bag, depending on the brand."
    elif "sand" in user_message:
        reply = "🏖️ River sand costs roughly ₹45–₹60 per cubic foot in most regions."
    elif "brick" in user_message:
        reply = "🧱 Standard red bricks usually cost ₹6–₹9 per piece."
    elif "labour" in user_message or "worker" in user_message:
        reply = "👷 Skilled labor costs about ₹700–₹900 per day, and unskilled around ₹500–₹650."
    elif "estimate" in user_message or "cost" in user_message:
        reply = "💰 I can help with rough cost estimation — please provide area in sq.ft and building type (basic/standard/premium)."
    elif "hi" in user_message or "hello" in user_message:
        reply = "👋 Hello there! Ask me about material prices, construction tips, or site planning."
    else:
        reply = "🤖 I’m learning more about construction every day! Try asking about materials, rates, or project advice."

    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
