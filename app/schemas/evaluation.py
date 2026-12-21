from pydantic import BaseModel, Field


class DimensionScores(BaseModel):
    relevance: int = Field(ge=0, le=5)
    technical_knowledge: int = Field(ge=0, le=5)
    reasoning: int = Field(ge=0, le=5)
    practical_application: int = Field(ge=0, le=5)
    completeness: int = Field(ge=0, le=5)
