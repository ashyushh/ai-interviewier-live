from app.config import settings


def connection_status() -> dict:
    configured = bool(settings.beyond_presence_api_key and settings.beyond_presence_api_url)
    return {
        "configured": configured,
        "message": "Beyond Presence is configured." if configured else "Beyond Presence is not configured; text mode is available.",
    }
