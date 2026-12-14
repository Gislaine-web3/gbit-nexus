import os
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")

AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").strip().lower()

def ask_ai(prompt: str) -> str:
    if not prompt or not prompt.strip():
        raise ValueError("O prompt não pode estar vazio.")

    if AI_PROVIDER == "gemini":
        from app.services.gemini_client import ask_gemini
        return ask_gemini(prompt)

    if AI_PROVIDER == "openai":
        from app.services.openai_client import ask_openai
        return ask_openai(prompt)

    raise RuntimeError(
        f"Provedor de IA não suportado: {AI_PROVIDER}"
    )