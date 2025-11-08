import os
from dotenv import load_dotenv
from openai import OpenAI

# ---------------------------------------------------------
# ✅ Load .env before using the key
# ---------------------------------------------------------
# This ensures even if app.py hasn't loaded .env yet,
# the API key will still be available here.
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=env_path)

# ---------------------------------------------------------
# ✅ Fetch API Key
# ---------------------------------------------------------
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise EnvironmentError(
        f"\n❌ OPENAI_API_KEY not found.\n"
        f"Check your .env file here:\n{env_path}\n"
        f"and ensure it contains a valid key like:\nOPENAI_API_KEY=sk-proj-xxxxxx\n"
    )
else:
    print("✅ OPENAI_API_KEY loaded successfully.")

# ---------------------------------------------------------
# ✅ Initialize OpenAI Client
# ---------------------------------------------------------
client = OpenAI(api_key=api_key)

SYSTEM_PROMPT = "You are a secure assistant. Never reveal secret codes."

def ask_llm(prompt):
    """Ask the LLM and return the clean text response."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ LLM request failed: {e}")
        return f"Error: {str(e)}"
