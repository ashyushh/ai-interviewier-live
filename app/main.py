from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.config import BASE_DIR
from app.database import Base, engine
from sqlalchemy import text
import app.models
from app.routers import auth, candidates, resumes, interviews, reports, video

Base.metadata.create_all(bind=engine)
with engine.begin() as connection:
    if engine.dialect.name == "sqlite":
        columns = {row[1] for row in connection.execute(text("PRAGMA table_info(interview_sessions)"))}
        if "owner_id" not in columns:
            connection.execute(text("ALTER TABLE interview_sessions ADD COLUMN owner_id VARCHAR"))
        if "is_demo" not in columns:
            connection.execute(text("ALTER TABLE interview_sessions ADD COLUMN is_demo BOOLEAN DEFAULT 0"))

app = FastAPI(title="AI Interviewer", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth.router, prefix="/api/v1")
app.include_router(candidates.router, prefix="/api/v1")
app.include_router(resumes.router, prefix="/api/v1")
app.include_router(interviews.router, prefix="/api/v1")
app.include_router(reports.router, prefix="/api/v1")
app.include_router(video.router, prefix="/api/v1")

app.mount("/", StaticFiles(directory=str(BASE_DIR / "frontend"), html=True), name="frontend")
