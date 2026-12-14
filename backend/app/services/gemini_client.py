import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")

def get_gemini_client():
    api_key = os.getenv("AI_API_KEY")

    if not api_key:
        raise RuntimeError("AI_API_KEY não configurada.")

    return genai.Client(api_key=api_key)

def ask_gemini(prompt: str) -> str:
    if not prompt or not prompt.strip():
        raise ValueError("O prompt não pode estar vazio.")

    model = os.getenv("AI_MODEL", "gemini-2.5-flash")
    client = get_gemini_client()

    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )

    if not response.text:
        raise RuntimeError("Gemini não retornou texto.")

    return response.text
