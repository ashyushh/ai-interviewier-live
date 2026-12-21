from fastapi import APIRouter
from app.services.beyond_presence_service import connection_status
from app.services.speech_service import status

router = APIRouter(prefix="/video", tags=["video"])


@router.get("/status")
def video_status():
    return {"avatar": connection_status(), "speech": status()}
