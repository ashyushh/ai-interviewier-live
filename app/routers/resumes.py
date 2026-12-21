import json
import secrets
import shutil
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, UploadFile
from sqlalchemy.orm import Session
from app.config import BASE_DIR, settings
from app.database import get_db
from app.models.session import InterviewSession
from app.models.resume import Resume
from app.services.pdf_service import extract_pdf
from app.services.resume_service import extract_profile
from app.utils.file_validation import safe_filename, validate_pdf

router = APIRouter(prefix="/sessions", tags=["resumes"])


@router.post("/{session_id}/resume")
async def upload_resume(session_id: str, file: UploadFile, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    content = await file.read()
    error = validate_pdf(file.filename or "", file.content_type or "", content, settings.max_upload_mb)
    if error:
        raise HTTPException(400, error)
    upload_dir = BASE_DIR / "uploads"
    upload_dir.mkdir(exist_ok=True)
    stored_name = f"{session_id}_{secrets.token_hex(12)}.pdf"
    path = upload_dir / stored_name
    path.write_bytes(content)
    try:
        text = extract_pdf(str(path))
    except Exception:
        path.unlink(missing_ok=True)
        raise HTTPException(400, "The PDF could not be processed. It may be encrypted or malformed.")
    if not text or len(text.strip()) < 30:
        path.unlink(missing_ok=True)
        raise HTTPException(422, "No extractable text was found. Scanned PDFs and OCR are not supported.")
    text = text[:settings.resume_char_budget]
    profile = extract_profile(text)
    resume = Resume(
        id=secrets.token_hex(16),
        session_id=session_id,
        stored_path=str(path),
        original_filename=safe_filename(file.filename or "resume.pdf"),
        extracted_text=text,
        profile_json=json.dumps(profile),
        processing_status="completed",
    )
    db.add(resume)
    session.profile_json = json.dumps(profile)
    session.status = "ready"
    db.commit()
    return {"session_id": session_id, "profile": profile}


@router.get("/{session_id}/profile")
def get_profile(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session or not session.profile_json:
        raise HTTPException(404, "Resume profile not found.")
    return {"session_id": session_id, **json.loads(session.profile_json)}


@router.put("/{session_id}/profile")
def update_profile(session_id: str, profile: dict, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    session.profile_json = json.dumps(profile)
    db.commit()
    return {"session_id": session_id, **profile}
