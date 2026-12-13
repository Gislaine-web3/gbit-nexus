from app.schemas.generator_schema import GeneratorRequest

KEYWORDS = {
    "auth": ("login", "autentica", "cadastro", "senha", "usuário", "usuario", "aluno"),
    "admin": ("admin", "painel administrativo", "gestão", "gestao"),
    "payments": ("pagamento", "pagamentos", "checkout", "cobrança", "cobranca"),
    "catalog": ("catálogo", "catalogo", "curso", "produto", "listagem"),
    "api": ("api", "integração", "integracao", "endpoint"),
    "realtime": ("tempo real", "websocket", "notificação", "notificacao", "chat"),
}


def analyze_requirements(payload: GeneratorRequest) -> dict:
    text = " ".join([payload.description, *payload.requirements]).lower()
    modules = ["frontend", "backend", "database"]
    features = [name for name, words in KEYWORDS.items() if any(word in text for word in words)]
    if payload.stack.frontend == "none":
        modules.remove("frontend")
    if payload.stack.backend == "none":
        modules.remove("backend")
    if payload.stack.database == "none":
        modules.remove("database")
    return {
        "modules": modules,
        "features": features,
        "requirements": payload.requirements,
        "summary": payload.description or "Projeto gerado pelo GBIT NEXUS.",
    }
