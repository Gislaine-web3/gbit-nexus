from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.agents.architect import build_project
from app.schemas.generator_schema import GeneratorRequest
from app.generators.zip_builder import build_zip

router = APIRouter(tags=["Code Generator"])


@router.post("/generator/create", summary="Planejar, gerar e baixar um projeto")
async def create_project(payload: GeneratorRequest):
    """Rota oficial: POST /api/generator/create."""
    try:
        project = build_project(payload)
        archive = build_zip(project["files"])
        headers = {
            "Content-Disposition": f'attachment; filename="{project["project_name"]}.zip"',
            "X-Generator": "GBIT-NEXUS-Architect",
            "X-GBIT-Modules": ",".join(project["modules"]),
            "X-GBIT-File-Count": str(len(project["files"])),
        }
        return StreamingResponse(
            archive,
            media_type="application/zip",
            headers=headers,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Falha ao gerar projeto: {exc}") from exc
