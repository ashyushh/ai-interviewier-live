from pydantic import BaseModel, Field


class AnswerSubmit(BaseModel):
    question_id: str
    answer_text: str = Field(min_length=1, max_length=5000)
    input_mode: str = "typed"


class SessionUpdate(BaseModel):
    candidate_name: str | None = Field(default=None, max_length=100)
    target_role: str | None = Field(default=None, max_length=150)
    mode: str | None = None
    difficulty: str | None = None
    duration_minutes: int | None = Field(default=None, ge=5, le=60)
