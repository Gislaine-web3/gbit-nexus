
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env", override=True)

AI_API_KEY = os.getenv("AI_API_KEY")
AI_MODEL = os.getenv("AI_MODEL", "gemini-3.8-flash")

def get_gemini_client():
    if not AI_API_KEY:
        raise RuntimeError("AI_API_KEY não configurada no .env.")

    return genai.Client(api_key=AI_API_KEY)

def ask_gemini(prompt: str) -> str:
    if not prompt.strip():
        raise ValueError("O prompt não pode estar vazio.")

    client = get_gemini_client()

    response = client.models.generate_content(
        model=AI_MODEL,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini não retornou texto.")

    return response.text