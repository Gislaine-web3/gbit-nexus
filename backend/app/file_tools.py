
import re
from pathlib import PurePath

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_provider import ask_ai

router = APIRouter(prefix="/files", tags=["AI File Tools"])

class GenerateFileRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=10, max_length=8000)

class RepairFileRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=160)
    content: str = Field(min_length=1, max_length=30000)
    instruction: str = Field(min_length=5, max_length=8000)

FORMATS = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript JSX",
    ".ts": "TypeScript",
    ".tsx": "TypeScript JSX",
    ".html": "HTML",
    ".css": "CSS",
    ".scss": "SCSS",
    ".json": "JSON",
    ".yaml": "YAML",
    ".yml": "YAML",
    ".xml": "XML",
    ".toml": "TOML",
    ".md": "Markdown",
    ".txt": "Texto simples",
    ".gitml": "GITML",
    ".sql": "SQL",
    ".java": "Java",
    ".c": "C",
    ".cpp": "C++",
    ".h": "C/C++ Header",
    ".php": "PHP",
    ".rb": "Ruby",
    ".go": "Go",
    ".rs": "Rust",
    ".sh": "Shell Script",
    ".bat": "Windows Batch",
    ".ps1": "PowerShell",
    ".svg": "SVG",
    ".csv": "CSV",
    ".ini": "INI",
    ".env": "Environment Variables",
    ".dockerfile": "Dockerfile",
    ".sql": "SQL",
}

def validate_filename(filename: str) -> str:
    name = filename.strip()

    if not name or name in {".", ".."}:
        raise ValueError("Informe um nome de arquivo válido.")

    if "/" in name or "\\" in name:
        raise ValueError("Informe somente o nome do arquivo, sem pastas.")

    if any(ord(char) < 32 for char in name):
        raise ValueError("O nome do arquivo contém caracteres inválidos.")

    return PurePath(name).name

def detect_format(filename: str) -> str:
    name = filename.lower()

    if name == "dockerfile":
        return "Dockerfile"

    if name == "makefile":
        return "Makefile"

    if name == ".gitignore":
        return "Arquivo de configuração Git"

    if name == ".env":
        return "Environment Variables"

    extension = PurePath(name).suffix.lower()

    return FORMATS.get(extension, "Arquivo de texto no formato solicitado")

def clean_response(response: str) -> str:
    content = response.strip()

    content = re.sub(
        r"^```[a-zA-Z0-9_+-]*\s*\n",
        "",
        content
    )

    content = re.sub(r"\n```$", "", content)

    return content.strip()

def build_generate_prompt(filename: str, description: str) -> str:
    file_format = detect_format(filename)

    return f"""
Você é o gerador universal de arquivos do GBIT NEXUS.

Crie o conteúdo completo de um único arquivo.

NOME: {filename}
FORMATO: {file_format}

DESCRIÇÃO:
{description}

REGRAS:
- Respeite rigorosamente o formato e a extensão solicitados.
- Produza somente o conteúdo do arquivo.
- Não crie outros arquivos.
- Não inclua explicações fora do arquivo.
- Não use cercas Markdown.
- Gere conteúdo válido e completo.
- Para JSON, retorne JSON válido.
- Para YAML, respeite a indentação.
- Para CSV, utilize cabeçalhos quando apropriado.
- Para HTML, gere estrutura completa quando solicitada.
- Para SVG, gere XML SVG válido.
- Para Markdown, utilize títulos e listas quando necessário.
- Para arquivos de configuração, respeite a sintaxe correspondente.
- Não invente chaves secretas, senhas ou credenciais reais.
- Para formatos desconhecidos, produza texto compatível com a extensão.
"""

def process_with_ai(prompt: str) -> str:
    result = clean_response(ask_ai(prompt))

    if not result:
        raise RuntimeError("A inteligência artificial retornou um arquivo vazio.")

    return result

@router.post("/generate")
def generate_single_file(payload: GenerateFileRequest):
    try:
        filename = validate_filename(payload.filename)

        code = process_with_ai(
            build_generate_prompt(filename, payload.description)
        )

        return {
            "filename": filename,
            "content": code,
            "format": detect_format(filename),
            "mode": "generate",
        }

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Não foi possível gerar o arquivo: {exc}",
        ) from exc

@router.post("/repair")
def repair_single_file(payload: RepairFileRequest):
    try:
        filename = validate_filename(payload.filename)
        file_format = detect_format(filename)

        prompt = f"""
Você é o agente de correção universal do GBIT NEXUS.

ARQUIVO: {filename}
FORMATO: {file_format}

ALTERAÇÃO SOLICITADA:
{payload.instruction}

CONTEÚDO ORIGINAL:
<arquivo>
{payload.content}
</arquivo>

REGRAS:
- Retorne o arquivo completo e atualizado.
- Preserve as funcionalidades existentes.
- Respeite a sintaxe do formato original.
- Corrija os problemas solicitados.
- Não retorne somente trechos.
- Não crie outros arquivos.
- Não utilize cercas Markdown.
- Não inclua explicações.
- Retorne somente o conteúdo final.
"""

        code = process_with_ai(prompt)

        return {
            "filename": filename,
            "content": code,
            "format": file_format,
            "mode": "repair",
        }

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Não foi possível atualizar o arquivo: {exc}",
        ) from exc