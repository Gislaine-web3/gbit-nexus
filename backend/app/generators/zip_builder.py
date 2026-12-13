import io
import os
import zipfile

EXCLUDED_DIRS = {"node_modules", ".venv", "venv", ".git", "__pycache__", ".pytest_cache", "dist", "build", ".next", ".cache"}
EXCLUDED_FILES = {".env", ".DS_Store", "Thumbs.db"}


def _safe_path(path: str) -> str | None:
    normalized = path.replace("\\\\", "/").lstrip("/")
    parts = normalized.split("/")
    if not normalized or any(part in {"..", ""} for part in parts):
        return None
    if any(part in EXCLUDED_DIRS for part in parts):
        return None
    if parts[-1] in EXCLUDED_FILES or parts[-1].endswith((".pyc", ".pyo", ".tmp", ".log")):
        return None
    if parts[-1].startswith(".env.") and parts[-1] != ".env.example":
        return None
    return "/".join(parts)


def build_zip(files: dict[str, str]) -> io.BytesIO:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path, content in files.items():
            safe_path = _safe_path(path)
            if safe_path is not None:
                archive.writestr(safe_path, content)
    buffer.seek(0)
    return buffer
