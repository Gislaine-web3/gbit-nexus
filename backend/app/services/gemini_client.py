
import os
import logging
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

logger = logging.getLogger(__name__)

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

    model = os.getenv("AI_MODEL", "gemini-3.8-flash")
    client = get_gemini_client()

    started_at = time.perf_counter()

    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(
                    thinking_level="LOW"
                )
            ),
        )

        elapsed = time.perf_counter() - started_at

        logger.info(
            "Gemini concluído | modelo=%s | tempo=%.2fs",
            model,
            elapsed,
        )

        if not response.text:
            raise RuntimeError("Gemini não retornou texto.")

        return response.text

    except Exception:
        elapsed = time.perf_counter() - started_at
        logger.exception(
            "Erro Gemini | modelo=%s | tempo=%.2fs",
            model,
            elapsed,
        )
        raise
