
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
import re

from app.generator import router as generator_router
from app.file_tools import router as file_tools_router

app = FastAPI(
    title="GBIT NEXUS API",
    description="AI Software Factory — project architect API",
    version="0.2.1",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# GBIT NEXUS — CODE GENERATOR
# Rota oficial: POST /api/generator/create
# ==========================================

app.include_router(generator_router, prefix="/api")
app.include_router(file_tools_router, prefix="/api")

# ==========================================
# ARCHITECT PLANNER
# ==========================================

class PlanRequest(BaseModel):
    description: str = Field(min_length=12, max_length=4000)
    preferred_stack: Literal[
        "auto", "react", "fastapi", "fullstack", "gitml"
    ] = "auto"
    language: Literal["pt", "en"] = "pt"

def make_plan(request: PlanRequest) -> dict:
    text = request.description.strip()
    lower = text.lower()
    words = re.findall(r"[a-zA-ZÀ-ÿ0-9]+", text)

    project_name = " ".join(words[:4]).title() or "New Project"
    is_en = request.language == "en"

    # --------------------------------------
    # STACK GITML
    # --------------------------------------

    if request.preferred_stack == "gitml":
        stack = ["GITML"]
        frontend = "GITML — interface declarativa"
        backend = "Não incluído — projeto frontend independente"
        database = "Não incluído — dados demonstrativos"

    elif request.preferred_stack == "react":
        stack = ["React", "TypeScript", "Vite"]
        frontend = "React + TypeScript + Vite"
        backend = "Optional API (to be defined)"
        database = "To be selected according to data requirements"

    elif request.preferred_stack == "fastapi":
        stack = ["Python", "FastAPI", "Pydantic"]
        frontend = "Frontend to be defined"
        backend = "Python + FastAPI"
        database = "SQLite for local MVP; evaluate GBIT DB integration"

    else:
        stack = ["React", "TypeScript", "Vite", "Python", "FastAPI"]
        frontend = "React + TypeScript + Vite"
        backend = "Python + FastAPI"
        database = "GBit DB adapter / SQLite during initial prototype"

    # --------------------------------------
    # FUNCTIONALITIES
    # --------------------------------------

    features = []

    terms = [
        (
            ["login", "autenticação", "authentication", "sign in"],
            "User authentication" if is_en else "Autenticação e gestão de usuários"
        ),
        (
            ["pagamento", "payments", "payment", "checkout"],
            "Payment flow and transaction history" if is_en else "Fluxo de pagamentos e histórico de transações"
        ),
        (
            ["curso", "aula", "learning", "course", "lesson"],
            "Course and learning content management" if is_en else "Gestão de cursos e conteúdos"
        ),
        (
            ["admin", "dashboard", "painel"],
            "Administrative dashboard" if is_en else "Painel administrativo"
        ),
        (
            ["relatório", "report", "analytics", "métrica"],
            "Reports and analytics" if is_en else "Relatórios e indicadores"
        ),
        (
            ["chat", "mensagem", "message"],
            "Messaging or chat module" if is_en else "Módulo de mensagens ou chat"
        ),
        (
            ["produto", "estoque", "product", "inventory"],
            "Product and inventory management" if is_en else "Gestão de produtos e estoque"
        ),
        (
            ["carrinho", "cart"],
            "Shopping cart" if is_en else "Carrinho de compras"
        ),
        (
            ["categoria", "categories"],
            "Product categories" if is_en else "Categorias de produtos"
        ),
        (
            ["contato", "contact"],
            "Contact section" if is_en else "Seção de contato"
        ),
    ]

    for keywords, label in terms:
        if any(keyword in lower for keyword in keywords):
            features.append(label)

    if not features:
        features = [
            "Core user journey and main screens" if is_en else "Fluxo principal do usuário e telas essenciais",
            "Data model and validation rules" if is_en else "Modelo de dados e regras de validação",
            "Responsive interface" if is_en else "Interface responsiva",
        ]

    features.extend([
        "Input validation and error handling" if is_en else "Validação de entradas e tratamento de erros",
        "Basic tests and documentation" if is_en else "Testes básicos e documentação",
    ])

    # --------------------------------------
    # ARCHITECTURE NOTES
    # --------------------------------------

    if request.preferred_stack == "gitml":
        notes = [
            "Projeto frontend gerado com GITML.",
            "A prévia HTML permite visualizar a interface no navegador.",
            "Backend e banco de dados não serão incluídos nesta configuração.",
            "Os dados demonstrativos não representam uma loja com pagamentos reais.",
        ]
    else:
        notes = [
            "This is an initial architecture proposal; review requirements before implementation."
            if is_en else
            "Esta é uma proposta inicial de arquitetura; revise os requisitos antes da implementação.",

            "Generated code must be reviewed and run in an isolated environment."
            if is_en else
            "O código gerado deve ser revisado e executado em ambiente isolado.",
        ]

    return {
        "project_name": project_name,
        "summary": (
            f"Initial plan based on: {text[:180]}"
            if is_en else
            f"Plano inicial baseado em: {text[:180]}"
        ),
        "recommended_stack": stack,
        "features": features,
        "architecture": {
            "frontend": frontend,
            "backend": backend,
            "database": database,
            "notes": notes,
        },
    }

# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": "gbit-nexus-api",
        "version": "0.2.1",
    }

# ==========================================
# LEGACY ARCHITECT PLANNER
# Mantido para compatibilidade
# ==========================================

@app.post("/architect/plan")
@app.post("/api/architect/plan")
def create_project_plan(request: PlanRequest):
    return make_plan(request)