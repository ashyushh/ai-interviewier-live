from pydantic import BaseModel, Field


class SessionCreate(BaseModel):
    candidate_name: str = Field(min_length=1, max_length=100)
    target_role: str = Field(min_length=1, max_length=150)
    mode: str = "text"
    difficulty: str = "intermediate"
    duration_minutes: int = Field(default=15, ge=5, le=60)
