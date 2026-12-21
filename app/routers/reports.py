import json
import secrets
import shutil
from datetime import datetime
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.config import BASE_DIR
from app.database import get_db
from app.models.session import InterviewSession
from app.models.question import InterviewQuestion
from app.models.answer import InterviewAnswer
from app.models.report import Report
from app.models.resume import Resume
from app.services.evaluation_service import evaluate
from app.services.report_service import write_pdf
from app.utils.scoring import answer_score, weighted_average

router = APIRouter(prefix="/sessions", tags=["reports"])


def build_report(session_id: str, db: Session):
    session = db.get(InterviewSession, session_id)
    questions = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).order_by(InterviewQuestion.sequence).all()
    evaluated = []
    category_totals = {}
    for question in questions:
        answer = db.query(InterviewAnswer).filter(InterviewAnswer.question_id == question.id).first()
        if not answer:
            continue
        result = evaluate(question.question_text, answer.answer_text, question.category)
        score = answer_score(result["scores"])
        evaluated.append({
            "question_id": question.id,
            "question": question.question_text,
            "category": question.category,
            "answer": answer.answer_text,
            "scores": result["scores"],
            "answer_score": score,
            "strengths": result["strengths"],
            "improvements": result["improvements"],
            "evidence": result["evidence"],
        })
        category_totals.setdefault(question.category, []).append(score)
    overall = weighted_average([item["answer_score"] for item in evaluated])
    category_scores = {category: round(sum(values) / len(values), 2) for category, values in category_totals.items()}
    completion_status = "completed" if len(evaluated) == len(questions) and questions else "partial"
    return {
        "candidate_name": session.candidate_name,
        "target_role": session.target_role,
        "interview_date": (session.completed_at or datetime.utcnow()).isoformat(),
        "mode": session.mode,
        "completion_status": completion_status,
        "overall_score": overall,
        "category_scores": category_scores,
        "questions": evaluated,
        "strengths": list(dict.fromkeys(s for item in evaluated for s in item["strengths"]))[:5],
        "improvement_areas": list(dict.fromkeys(i for item in evaluated for i in item["improvements"]))[:5],
        "recommended_practice": ["Practise concise, structured answers.", "Add concrete examples and trade-offs."],
        "overall_assessment": "A practice score based on the configured answer rubric. It is not an objective measure or hiring prediction.",
        "rubric_version": session.rubric_version,
        "questions_answered": len(evaluated),
        "questions_planned": len(questions),
    }


@router.post("/{session_id}/complete")
def complete(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    session.completed_at = datetime.utcnow()
    session.status = "completed"
    report_data = build_report(session_id, db)
    report_data["completion_status"] = "partial" if report_data["questions_answered"] < report_data["questions_planned"] else "completed"
    session.partial = report_data["completion_status"] == "partial"
    existing = db.query(Report).filter(Report.session_id == session_id).first()
    if existing:
        existing.report_json = json.dumps(report_data)
    else:
        db.add(Report(id=secrets.token_hex(16), session_id=session_id, report_json=json.dumps(report_data), rubric_version=session.rubric_version))
    db.commit()
    return report_data


@router.get("/{session_id}/report")
def get_report(session_id: str, db: Session = Depends(get_db)):
    report = db.query(Report).filter(Report.session_id == session_id).first()
    if not report:
        raise HTTPException(404, "Report not found.")
    return json.loads(report.report_json)


@router.get("/{session_id}/report.pdf")
def report_pdf(session_id: str, db: Session = Depends(get_db)):
    report = db.query(Report).filter(Report.session_id == session_id).first()
    if not report:
        raise HTTPException(404, "Report not found.")
    report_dir = BASE_DIR / "reports"
    report_dir.mkdir(exist_ok=True)
    path = report_dir / f"{session_id}.pdf"
    write_pdf(json.loads(report.report_json), str(path))
    return FileResponse(path, media_type="application/pdf", filename="interview-report.pdf")


@router.delete("/{session_id}")
def delete_session(session_id: str, db: Session = Depends(get_db)):
    session = db.get(InterviewSession, session_id)
    if not session:
        raise HTTPException(404, "Session not found.")
    resumes = db.query(Resume).filter(Resume.session_id == session_id).all()
    for resume in resumes:
        Path(resume.stored_path).unlink(missing_ok=True)
    questions = db.query(InterviewQuestion).filter(InterviewQuestion.session_id == session_id).all()
    for question in questions:
        db.query(InterviewAnswer).filter(InterviewAnswer.question_id == question.id).delete()
        db.delete(question)
    db.query(Report).filter(Report.session_id == session_id).delete()
    db.query(Resume).filter(Resume.session_id == session_id).delete()
    db.delete(session)
    db.commit()
    (BASE_DIR / "reports" / f"{session_id}.pdf").unlink(missing_ok=True)
    return {"deleted": True}
