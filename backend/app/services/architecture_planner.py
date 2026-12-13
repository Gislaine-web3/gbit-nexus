def create_plan(project_name: str, analysis: dict, stack) -> dict:
    files = ["README.md", "ARCHITECTURE.md", ".gitignore"]
    if "frontend" in analysis["modules"]:
        if stack.frontend == "gitml":
            files += ["frontend/site.gitml", "frontend/preview.html", "frontend/README.md"]
        else:
            files += [
                "frontend/package.json", "frontend/index.html",
                "frontend/src/main.tsx", "frontend/src/App.tsx",
                "frontend/src/style.css", "frontend/vite.config.ts", "frontend/tsconfig.json",
            ]
    if "backend" in analysis["modules"]:
        files += [
            "backend/requirements.txt", "backend/app/__init__.py",
            "backend/app/main.py", "backend/app/routes/health.py",
        ]
        if "auth" in analysis["features"]:
            files += ["backend/app/routes/auth.py"]
        if "payments" in analysis["features"]:
            files += ["backend/app/routes/payments.py"]
    if "database" in analysis["modules"]:
        files += ["database/README.md"]
    return {
        "project_name": project_name,
        "modules": analysis["modules"],
        "features": analysis["features"],
        "file_manifest": files,
        "stack": stack.model_dump(),
        "summary": analysis["summary"],
    }
