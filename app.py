from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
import os
from groq import Groq

# Load the API key from .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

app = Flask(__name__)

def review_code(code):
    """Send code to AI and return the review."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """You are an expert senior software developer conducting a code review.
When given code, analyze it and provide structured feedback in these exact sections:

1. BUGS - Any errors or issues that would cause the code to break
2. IMPROVEMENTS - Specific suggestions to make the code better
3. BEST PRACTICES - Industry standards or conventions not being followed
4. READABILITY - Feedback on naming, structure, and clarity

Be specific, constructive, and explain WHY each issue matters.
Keep your tone helpful, like a mentor reviewing a junior developer's work.
Do not use markdown symbols like # or * in your response.
Use plain text only with clear section headers and numbered points."""
            },
            {
                "role": "user",
                "content": f"Please review this code:\n\n{code}"
            }
        ]
    )

    return response.choices[0].message.content

@app.route("/")
def index():
    """Serve the main page."""
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():
    """Receive code from the web page and return a review."""
    data = request.get_json()
    code = data.get("code", "")

    if not code.strip():
        return jsonify({"error": "No code provided."}), 400

    result = review_code(code)
    return jsonify({"review": result})

if __name__ == "__main__":
    app.run(debug=True)