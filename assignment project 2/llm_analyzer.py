import time
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found!")

# Initialize Gemini
client = genai.Client(api_key=API_KEY)


def analyze_password(password):

    prompt = f"""
    You are a cybersecurity expert.

    Analyze this test password:
    {password}

    Explain:
    1. Its security strengths.
    2. Its weaknesses.
    3. How an attacker might guess it.
    4. How to improve it.

    Give a clear, beginner-friendly explanation.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except Exception as e:
            if "503" in str(e) and attempt < 2:
                print("Gemini is busy. Retrying...")
                time.sleep(3)
            else:
                return f"AI analysis unavailable: {e}"


if __name__ == "__main__":
    result = analyze_password("TestPassword2026!")
    print(result)