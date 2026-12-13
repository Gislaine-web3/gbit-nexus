
from app.services.openai_client import ask_openai

try:
    resposta = ask_openai(
        "Responda apenas: GBIT NEXUS conectado à OpenAI!"
    )


    print("\nCONEXÃO REALIZADA:")
    print(resposta)

except Exception as erro:
    print("\nERRO NA CONEXÃO:")
    print(type(erro).__name__, str(erro))