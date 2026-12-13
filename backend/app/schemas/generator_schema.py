
import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class StackConfig(BaseModel):
    frontend: Literal["react", "gitml", "none"] = "react"
    backend: Literal["fastapi", "none"] = "fastapi"
    database: Literal["sqlite", "file", "none"] = "sqlite"


class GeneratorRequest(BaseModel):
    project_name: str = Field(
        default="meu-projeto",
        min_length=1,
        max_length=60
    )

    description: str = Field(
        default="",
        max_length=10000
    )

    requirements: list[str] = Field(
        default_factory=list,
        max_length=40
    )

    stack: StackConfig = Field(
        default_factory=StackConfig
    )

    @field_validator("project_name")
    @classmethod
    def validate_project_name(cls, value: str) -> str:
        normalized = re.sub(
            r"[^a-zA-Z0-9_-]+",
            "-",
            value.strip()
        ).strip("-_")

        if not normalized:
            raise ValueError("Informe um nome de projeto válido.")

        return normalized[:60]

    @field_validator("requirements")
    @classmethod
    def clean_requirements(cls, values: list[str]) -> list[str]:
        cleaned = [
            item.strip()
            for item in values
            if item.strip()
        ]

        if len(cleaned) > 40:
            raise ValueError("Informe no máximo 40 requisitos.")

        return cleaned
