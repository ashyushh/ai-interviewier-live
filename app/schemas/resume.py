from typing import Any
from pydantic import BaseModel


class ResumeProfile(BaseModel):
    candidate_name: str | None = None
    education: list[dict[str, Any]] = []
    skills: list[str] = []
    projects: list[dict[str, Any]] = []
    experience: list[dict[str, Any]] = []
    certifications: list[str] = []
    achievements: list[str] = []
    missing_or_unclear: list[str] = []
