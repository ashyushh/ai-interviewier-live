from app.schemas.resume import ResumeProfile
from app.services.groq_service import available, parse_resume


def fallback_profile(text: str) -> dict:
    return {
        "candidate_name": None,
        "education": [],
        "skills": [],
        "projects": [],
        "experience": [],
        "certifications": [],
        "achievements": [],
        "missing_or_unclear": ["Structured profile unavailable; role-only interview may be used."],
    }


def extract_profile(text: str) -> dict:
    if not available():
        return fallback_profile(text)
    try:
        profile = parse_resume(text)
        return ResumeProfile.model_validate(profile).model_dump()
    except Exception:
        return fallback_profile(text)
