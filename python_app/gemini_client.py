import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

FALLBACK_MODELS = [
    model.strip()
    for model in os.getenv(
        "GEMINI_FALLBACK_MODELS",
        "gemini-2.5-flash,gemini-2.0-flash"
    ).split(",")
    if model.strip()
]


def generate_with_gemini(prompt: str) -> str:
    if not GEMINI_API_KEY:
        print("GEMINI_API_KEY is missing. Using fallback template.")
        return ""

    client = genai.Client(api_key=GEMINI_API_KEY)

    models_to_try = []

    if GEMINI_MODEL:
        models_to_try.append(GEMINI_MODEL)

    for model in FALLBACK_MODELS:
        if model not in models_to_try:
            models_to_try.append(model)

    for model in models_to_try:
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                if response.text:
                    return response.text.strip()

            except Exception as error:
                error_text = str(error)
                print(f"Gemini failed on {model}, attempt {attempt + 1}: {error_text}")

                if "503" in error_text or "UNAVAILABLE" in error_text:
                    time.sleep(3 * (attempt + 1))
                    continue

                break

    print("All Gemini attempts failed. Using fallback template.")
    return ""