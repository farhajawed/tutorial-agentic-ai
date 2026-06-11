# --- Imports ---
from dotenv import load_dotenv
import os
import anthropic

# --- Configuration ---
load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit("Missing ANTHROPIC_API_KEY in .env")

# --- Client Initialization ---
client = anthropic.Anthropic(api_key=api_key)

# --- Prompt ---
prompt = "Tell me something about Baltimore and Elkridge."

# --- API Call ---
response = client.messages.create(
    model="claude-haiku-4-5",
    messages=[
        {"role": "user", "content": prompt}
    ],
    max_tokens=100,
    temperature=0.7,
)

# --- Output ---
print("Question:", prompt)
print("Response:\n", response.content[0].text)
