from dotenv import load_dotenv
import os
import sys
from groq import Groq

# Load the API key from .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Connect to Groq
client = Groq(api_key=api_key)

def get_code_from_user():
    """Get code either from a file argument or from direct input."""

    # Way 1: User provided a file path e.g. python3 main.py mycode.py
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' not found.")
            sys.exit(1)
        with open(file_path, "r") as f:
            code = f.read()
        print(f"Reviewing file: {file_path}\n")
        return code

    # Way 2: Ask user to paste code directly
    print("Paste your code below.")
    print("When done, press Enter then Ctrl+D (Mac/Linux) to submit:")
    print("-" * 40)
    code = sys.stdin.read()
    return code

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

def format_review(review):
    """Format and print the review cleanly."""

    # Split the review into lines and clean up markdown symbols
    lines = review.split("\n")
    cleaned_lines = []

    for line in lines:
        # Remove common markdown symbols
        line = line.replace("###", "").replace("##", "").replace("#", "")
        line = line.replace("**", "").replace("*", "-")
        line = line.strip()
        cleaned_lines.append(line)

    # Print each line
    for line in cleaned_lines:
        print(line)

def main():
    print("=" * 40)
    print("   AI Code Reviewer")
    print("=" * 40)
    print()

    code = get_code_from_user()

    if not code.strip():
        print("No code provided. Exiting.")
        sys.exit(1)

    print("Reviewing your code, please wait...\n")
    review = review_code(code)

    print("=" * 40)
    print("   REVIEW RESULTS")
    print("=" * 40)
    print()
    format_review(review)
    print()
    print("=" * 40)
    print("   END OF REVIEW")
    print("=" * 40)

if __name__ == "__main__":
    main()