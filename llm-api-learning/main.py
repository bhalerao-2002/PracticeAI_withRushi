import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Read credentials and model configuration
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing.")

if not model:
    raise ValueError("GEMINI_MODEL is missing.")

# Create API Client
client = genai.Client(api_key=api_key)

# Sent request to LLM
response = client.models.generate_content(
    model = model,
    contents = "What is 3 +5 ?"
)

# Display the response
print("\n---GEMINI RESPONSE ---\n")
print(response.text)