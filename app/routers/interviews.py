import json
import secrets
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.session import InterviewSession
from app.models.question import InterviewQuestion
from app.models.answer import InterviewAnswer
from app.schemas.interview import AnswerSubmit
from app.services.groq_service import available, plan_interview
from app.services.question_service import fallback_plan
from app.services.interview_service import question_count
from app.services.evaluation_service import evaluate
from app.utils.scoring import answer_score

router = APIRouter(prefix="/sessions", tags=["interviews"])


@router.post("/{session_id}/plan")
def create_plan(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    count = question_count(session.duration_minutes)
    profile = json.loads(session.profile_json) if session.profile_json else {}
    try:
        plan = plan_interview(session.target_role, session.difficulty, profile, count) if available() else fallback_plan(count)
        questions = plan["questions"][:count]
        if len(questions) < count:
            questions = fallback_plan(count)["questions"]
    except Exception:
        questions = fallback_plan(count)["questions"]
    db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).delete()
    session_prefix = session_id.replace("-", "")[:12]
    for index, item in enumerate(questions):
        plan_id = str(item.get("id", f"q-{index + 1:03d}"))
        question_id = f"{session_prefix}-{index + 1:03d}-{plan_id[-12:]}"
        db.add(InterviewQuestion(
            id=question_id,
            session_id=session_id,
            sequence=index,
            category=item.get("category", "General"),
            question_text=item["question_text"],
            competency=item.get("competency", "General competency"),
            criteria_json=json.dumps(item.get("criteria", [])),
            is_follow_up=bool(item.get("is_follow_up", False)),
        ))
    session.plan_json = json.dumps(questions)
    session.status = "ready"
    session.current_sequence = 0
    db.commit()
    return {"session_id": session_id, "questions": questions}


@router.post("/{session_id}/start")
def start(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    if not db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).first():
        raise HTTPException(409, "Generate an interview plan before starting.")
    session.status = "in_progress"
    session.current_sequence = 0
    db.commit()
    return {"session_id": session_id, "status": session.status}


@router.get("/{session_id}/current-question")
def current_question(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    question = db.query(InterviewQuestion).filter(
        InterviewQuestion.session_id == session_id,
        InterviewQuestion.sequence == session.current_sequence,
    ).first()
    if not question:
        return {"complete": True}
    total = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).count()
    return {
        "complete": False,
        "question": {
            "id": question.id,
            "question_text": question.question_text,
            "category": question.category,
            "competency": question.competency,
        },
        "progress": {"current": session.current_sequence + 1, "total": total},
    }


@router.post("/{session_id}/answers")
def submit_answer(session_id: str, payload: AnswerSubmit, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    question = db.get(InterviewQuestion, payload.question_id)
    if not question or question.session_id != session_id:
        raise HTTPException(404, "Question not found.")
    if db.query(InterviewAnswer).filter(InterviewAnswer.question_id == payload.question_id).first():
        raise HTTPException(409, "Question already answered.")
    db.add(InterviewAnswer(
        id=secrets.token_hex(16),
        question_id=payload.question_id,
        answer_text=payload.answer_text.strip(),
        input_mode=payload.input_mode,
    ))
    db.commit()
    return {"saved": True}


@router.post("/{session_id}/next")
def next_question(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    session.current_sequence += 1
    db.commit()
    return current_question(session_id, db)
