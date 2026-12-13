from app.schemas.generator_schema import GeneratorRequest
from app.services.requirement_analyzer import analyze_requirements
from app.services.architecture_planner import create_plan
from app.generators.code_generator import generate_files


def build_project(payload: GeneratorRequest) -> dict:
    analysis = analyze_requirements(payload)
    plan = create_plan(payload.project_name, analysis, payload.stack)
    files = generate_files(plan, payload.description, payload.requirements)
    return {
        "project_name": plan["project_name"],
        "modules": plan["modules"],
        "features": plan["features"],
        "manifest": plan["file_manifest"],
        "files": files,
    }
