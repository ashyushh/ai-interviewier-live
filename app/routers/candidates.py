from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import secrets
from app.database import get_db
from app.models.session import InterviewSession
from app.schemas.candidate import SessionCreate
from app.schemas.interview import SessionUpdate
from app.auth import AuthContext, require_auth

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("")
def create_session(payload: SessionCreate, db: Session = Depends(get_db), context: AuthContext = Depends(require_auth)):
    name = payload.candidate_name.strip()
    role = payload.target_role.strip()
    if not name or not role:
        raise HTTPException(422, "Name and role are required.")
    if payload.mode not in ("text", "video"):
        raise HTTPException(422, "Mode must be text or video.")
    if payload.difficulty not in ("beginner", "intermediate", "advanced"):
        raise HTTPException(422, "Invalid difficulty.")
    session = InterviewSession(
        id=secrets.token_urlsafe(24),
        candidate_name=name,
        target_role=role,
        mode=payload.mode,
        difficulty=payload.difficulty,
        duration_minutes=payload.duration_minutes,
        status="created",
        owner_id=context.account_id,
        is_demo=context.is_demo,
    )
    db.add(session)
    db.commit()
    return {"session_id": session.id, "candidate_name": name, "target_role": role}


@router.get("/{session_id}")
def get_session(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    return {
        "id": session.id,
        "candidate_name": session.candidate_name,
        "target_role": session.target_role,
        "mode": session.mode,
        "difficulty": session.difficulty,
        "duration_minutes": session.duration_minutes,
        "status": session.status,
    }


@router.put("/{session_id}")
def update_session(session_id: str, payload: SessionUpdate, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    updates = payload.model_dump(exclude_none=True)
    if "mode" in updates and updates["mode"] not in ("text", "video"):
        raise HTTPException(422, "Mode must be text or video.")
    if "difficulty" in updates and updates["difficulty"] not in ("beginner", "intermediate", "advanced"):
        raise HTTPException(422, "Invalid difficulty.")
    for key, value in updates.items():
        if isinstance(value, str):
            value = value.strip()
        setattr(session, key, value)
    db.commit()
    return {"session_id": session_id, "updated": True}
