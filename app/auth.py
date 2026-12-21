import base64
import hashlib
import hmac
import secrets
from datetime import datetime, timedelta
from dataclasses import dataclass
from fastapi import Cookie, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.account import Account, AuthSession

AUTH_COOKIE = "ai_interviewer_auth"


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)
    return "pbkdf2_sha256$200000$" + base64.b64encode(salt).decode() + "$" + base64.b64encode(derived).decode()


def verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, iterations, salt_encoded, hash_encoded = stored.split("$", 3)
        if algorithm != "pbkdf2_sha256":
            return False
        salt = base64.b64decode(salt_encoded)
        expected = base64.b64decode(hash_encoded)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, int(iterations))
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError):
        return False


@dataclass
class AuthContext:
    account_id: str | None
    is_demo: bool


def get_auth_context(
    ai_interviewer_auth: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
) -> AuthContext | None:
    if not ai_interviewer_auth:
        return None
    auth_session = db.get(AuthSession, ai_interviewer_auth)
    if not auth_session or auth_session.expires_at <= datetime.utcnow():
        return None
    if auth_session.is_demo:
        return AuthContext(account_id=None, is_demo=True)
    account = db.get(Account, auth_session.account_id) if auth_session.account_id else None
    if not account or not account.is_active:
        return None
    return AuthContext(account_id=account.id, is_demo=False)


def require_auth(context: AuthContext | None = Depends(get_auth_context)) -> AuthContext:
    if context is None:
        raise HTTPException(status_code=401, detail="Please log in or use Try Demo.")
    return context


def create_auth_session(db: Session, account_id: str | None = None, is_demo: bool = False) -> str:
    token = secrets.token_urlsafe(32)
    db.add(AuthSession(
        id=token,
        account_id=account_id,
        is_demo=is_demo,
        expires_at=datetime.utcnow() + timedelta(days=7),
    ))
    db.commit()
    return token
