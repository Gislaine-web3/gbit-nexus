
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

BACKEND_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BACKEND_DIR / ".env")

def get_openai_client():
    api_key = os.getenv("AI_API_KEY")

    if not api_key:
        raise RuntimeError("AI_API_KEY não configurada.")

    return OpenAI(api_key=api_key)

def ask_openai(prompt: str) -> str:
    if not prompt or not prompt.strip():
        raise ValueError("O prompt não pode estar vazio.")

    model = os.getenv("AI_MODEL", "gpt-4.1-mini")
    client = get_openai_client()

    response = client.responses.create(
        model=model,
        input=prompt,
    )

    if not response.output_text:
        raise RuntimeError("OpenAI não retornou texto.")

    return response.output_text