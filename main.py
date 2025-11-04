from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "AI Assistant API is running 🚀"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").lower()

    responses = {
        "hello": "Hey there! 👋 How can I help you with your construction project today?",
        "estimate": "You can use our Cost Estimator to get instant project estimates!",
        "progress": "Project tracking is under development 🏗️ but will be added soon.",
        "materials": "Common materials include cement, steel, sand, and bricks. I can help you estimate their cost!",
        "bye": "Goodbye! 👷 Stay safe on site!"
    }

    # Simple logic (you’ll later replace this with AI model or NLP)
    for key in responses:
        if key in user_message:
            reply = responses[key]
            break
    else:
        generic_responses = [
            "I'm not sure I understood. Could you please rephrase?",
            "Let's talk about your site or budget — what would you like to discuss?",
            "I’m learning every day! Try asking about cost, materials, or project plans."
        ]
        reply = random.choice(generic_responses)

    return jsonify({"reply": reply})
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
