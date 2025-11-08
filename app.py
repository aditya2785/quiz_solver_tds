import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from solver.quiz_handler import handle_quiz
from utils.logger import log_event

# ---------------------------------------------------
# 1. Load Environment Variables
# ---------------------------------------------------
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

SECRET = os.getenv("SECRET_KEY")
OPENAI_KEY = os.getenv("OPENAI_API_KEY")

# ---------------------------------------------------
# 2. Environment Check (Startup Validation)
# ---------------------------------------------------
print("\n🔍 Checking Environment Configuration...")
if not SECRET:
    print("❌ SECRET_KEY not found in .env file")
else:
    print("✅ SECRET_KEY loaded")

if not OPENAI_KEY:
    print("[OK] OPENAI_API_KEY loaded successfully.")

else:
    print("[OK] OPENAI_API_KEY loaded successfully.")


print("---------------------------------------------------\n")

# ---------------------------------------------------
# 3. Flask App Setup
# ---------------------------------------------------
app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    """Health check endpoint."""
    return jsonify({"message": "LLM Quiz Solver API running ✅"})

@app.route("/solve", methods=["POST"])
def solve_quiz():
    """Main endpoint for solving quizzes."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Invalid JSON format"}), 400

        email = data.get("email")
        secret = data.get("secret")
        url = data.get("url")

        if not email or not secret or not url:
            return jsonify({"error": "Missing required fields"}), 400

        if secret != SECRET:
            log_event(f"Forbidden request with wrong secret from {email}")
            return jsonify({"error": "Forbidden"}), 403

        result = handle_quiz(email, secret, url)
        log_event(f"Quiz solved successfully for {email}")
        return jsonify(result), 200

    except Exception as e:
        log_event(f"Error in /solve: {str(e)}")
        return jsonify({"error": str(e)}), 500


# ---------------------------------------------------
# 4. Run Server
# ---------------------------------------------------
if __name__ == "__main__":
    print("🚀 Starting Flask Server...")
    print("🌐 API available at: http://127.0.0.1:5000/solve\n")
    app.run(host="0.0.0.0", port=5000, debug=True)
""