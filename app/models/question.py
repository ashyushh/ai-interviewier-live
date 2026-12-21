from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class InterviewQuestion(Base):
    __tablename__ = "interview_questions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    session_id: Mapped[str] = mapped_column(String, ForeignKey("interview_sessions.id"), index=True)
    sequence: Mapped[int] = mapped_column(Integer)
    category: Mapped[str] = mapped_column(String)
    question_text: Mapped[str] = mapped_column(String)
    competency: Mapped[str] = mapped_column(String)
    criteria_json: Mapped[str] = mapped_column(String)
    is_follow_up: Mapped[bool] = mapped_column(Boolean, default=False)
