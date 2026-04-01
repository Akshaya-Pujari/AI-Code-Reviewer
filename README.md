# AI Code Reviewer

An AI-powered code review tool built with Python and Flask.
Paste your code and get instant feedback from an AI senior developer —
covering bugs, improvements, best practices, and readability.

## Features

- Web interface for pasting and reviewing code
- AI-powered feedback using Llama 3.3 via Groq API
- Structured review covering bugs, improvements, best practices, and readability
- CLI tool for reviewing code files directly from the terminal

## Tech Stack

- Python 3.13
- Flask (web framework)
- Groq API (AI model: Llama 3.3 70b)
- HTML + CSS + JavaScript (frontend)

## Getting Started

### 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-code-reviewer.git
cd ai-code-reviewer

### 2. Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

### 3. Install dependencies
pip install flask groq python-dotenv

### 4. Set up your API key
Create a .env file in the root directory:
GROQ_API_KEY=your_groq_api_key_here

Get a free API key at: https://console.groq.com

### 5. Run the web app
python3 app.py

Then open http://127.0.0.1:5000 in your browser.

### 6. Or use the CLI tool
python3 main.py mycode.py   # review a file
python3 main.py             # paste code directly

## Project Structure

ai-code-reviewer/
├── app.py          # Flask web server
├── main.py         # CLI tool
├── templates/
│   └── index.html  # Web interface
├── .env            # API key (not committed to GitHub)
└── .gitignore      # Ignores .env and other files

## Author

Sai Akshaya Pujari — github.com/Akshaya-Pujari