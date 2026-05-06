import google.generativeai as genai
from app.config import GEMINI_API_KEY, GEMINI_MODEL, AUDIO_FILE, SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)


def polish_voice_prompt() -> str:
    """Uploads the recorded WAV to Gemini and returns a polished prompt."""
    audio_file = genai.upload_file(path=AUDIO_FILE)
    model = genai.GenerativeModel(
        model_name=GEMINI_MODEL,
        system_instruction=SYSTEM_PROMPT,
    )
    response = model.generate_content(
        ["Polish this voice prompt:", audio_file]
    )
    return response.text.strip()

