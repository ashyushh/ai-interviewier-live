from datetime import datetime
from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    candidate_name: Mapped[str] = mapped_column(String, nullable=False)
    target_role: Mapped[str] = mapped_column(String, nullable=False)
    mode: Mapped[str] = mapped_column(String, default="text")
    difficulty: Mapped[str] = mapped_column(String, default="intermediate")
    duration_minutes: Mapped[int] = mapped_column(Integer, default=15)
    status: Mapped[str] = mapped_column(String, default="created")
    profile_json: Mapped[str | None] = mapped_column(String, nullable=True)
    plan_json: Mapped[str | None] = mapped_column(String, nullable=True)
    current_sequence: Mapped[int] = mapped_column(Integer, default=0)
    partial: Mapped[bool] = mapped_column(default=False)
    rubric_version: Mapped[str] = mapped_column(String, default="1.0")
    owner_id: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    is_demo: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
