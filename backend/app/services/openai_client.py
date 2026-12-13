
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# Carrega o .env localizado na pasta backend
BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")

AI_PROVIDER = os.getenv("AI_PROVIDER", "openai")
AI_API_KEY = os.getenv("AI_API_KEY")
AI_MODEL = os.getenv("AI_MODEL", "gpt-4.1-mini")

def get_openai_client():
    if AI_PROVIDER != "openai":
        raise RuntimeError("O provedor configurado não é OpenAI.")

    if not AI_API_KEY:
        raise RuntimeError("AI_API_KEY não foi configurada no arquivo .env.")

    return OpenAI(api_key=AI_API_KEY)

def ask_openai(prompt: str) -> str:
    if not prompt.strip():
        raise ValueError("O prompt não pode estar vazio.")

    client = get_openai_client()

    response = client.responses.create(
        model=AI_MODEL,
        input=prompt,
    )

    return response.output_text