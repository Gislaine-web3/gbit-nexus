
from app.services.gemini_client import ask_gemini

try:
    resposta = ask_gemini(
        "Responda apenas: GBIT NEXUS conectado ao Gemini!"
    )

    print("\nCONEXÃO REALIZADA:")
    print(resposta)

except Exception as erro:
    print("\nERRO NA CONEXÃO:")
    print(type(erro).__name__, str(erro))