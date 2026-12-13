import re
from pathlib import PurePath

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.gemini_client import ask_gemini

router = APIRouter(prefix="/files", tags=["AI File Tools"])


class GenerateFileRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=10, max_length=8000)


class RepairFileRequest(BaseModel):
    filename: str = Field(min_length=1, max_length=160)
    content: str = Field(min_length=1, max_length=30000)
    instruction: str = Field(min_length=5, max_length=8000)


def validate_filename(filename: str) -> str:
    name = filename.strip()

    if not name or name in {".", ".."}:
        raise ValueError("Informe um nome de arquivo válido.")

    if "/" in name or "\\" in name:
        raise ValueError("Informe somente o nome de um arquivo, sem pastas.")

    return PurePath(name).name


def clean_code_response(response: str) -> str:
    code = response.strip()

    # Remove cercas Markdown caso o Gemini as inclua.
    code = re.sub(r"^```[a-zA-Z0-9_+-]*\s*\n", "", code)
    code = re.sub(r"\n```$", "", code)

    return code.strip()


@router.post("/generate")
def generate_single_file(payload: GenerateFileRequest):
    try:
        filename = validate_filename(payload.filename)

        prompt = f"""
Você é o gerador de código do GBIT NEXUS.

Crie um único arquivo de código completo e funcional.

Nome do arquivo: {filename}

Descrição do que o arquivo deve fazer:
{payload.description}

Regras obrigatórias:
- Gere somente o conteúdo do arquivo solicitado.
- Não gere outros arquivos.
- Não use Markdown ou cercas de código.
- Não inclua explicações antes ou depois do código.
- Inclua imports e implementações necessários.
- Não invente dependências que não sejam necessárias.
"""

        code = clean_code_response(ask_gemini(prompt))

        if not code:
            raise RuntimeError("O Gemini retornou um arquivo vazio.")

        return {
            "filename": filename,
            "content": code,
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

        prompt = f"""
Você é o agente de correção e atualização de código do GBIT NEXUS.

Analise o arquivo existente e aplique a alteração solicitada.

Nome do arquivo: {filename}

SOLICITAÇÃO:
{payload.instruction}

CONTEÚDO ATUAL DO ARQUIVO:
<arquivo>
{payload.content}
</arquivo>

Regras obrigatórias:
- Retorne o arquivo completo já atualizado.
- Preserve as funcionalidades existentes que não precisam ser alteradas.
- Corrija erros relacionados à solicitação.
- Não retorne apenas trechos ou exemplos.
- Não gere outros arquivos.
- Não use Markdown ou cercas de código.
- Não inclua explicações antes ou depois do código.
- Retorne somente o conteúdo final do arquivo.
"""

        code = clean_code_response(ask_gemini(prompt))

        if not code:
            raise RuntimeError("O Gemini retornou um arquivo vazio.")

        return {
            "filename": filename,
            "content": code,
            "mode": "repair",
        }

    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Não foi possível atualizar o arquivo: {exc}",
        ) from exc
