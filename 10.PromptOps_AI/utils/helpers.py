from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(prompt):
    """
    Generate an AI response using Gemini.
    """

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return response.text

    except Exception as e:

        error_message = str(e)

    if "503" in error_message or "UNAVAILABLE" in error_message:
        return "Error: Gemini is currently busy. Please try again after a few seconds."

    elif "429" in error_message:
        return "Error: API request limit reached. Please try again later."

    elif "404" in error_message:
        return "Error: Gemini model not found. Please check your model configuration."

    else:
        return f"Error: {error_message}"