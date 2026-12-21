import re
import secrets
from fastapi import APIRouter, Depends, Response, Cookie
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.auth import AUTH_COOKIE, create_auth_session, get_auth_context, hash_password, verify_password
from app.database import get_db
from app.models.account import Account, AuthSession

router = APIRouter(prefix="/auth", tags=["authentication"])


class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=1, max_length=128)


def set_auth_cookie(response: Response, token: str):
    response.set_cookie(AUTH_COOKIE, token, httponly=True, samesite="lax", max_age=7 * 24 * 60 * 60)


@router.post("/signup")
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    name = payload.name.strip()
    email = payload.email.strip().lower()
    if not name:
        return JSONResponse(status_code=422, content={"detail": "Name is required."})
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return JSONResponse(status_code=422, content={"detail": "Enter a valid email address."})
    if db.query(Account).filter(Account.email == email).first():
        return JSONResponse(status_code=409, content={"detail": "An account with this email already exists."})
    account = Account(id=secrets.token_urlsafe(24), name=name, email=email, password_hash=hash_password(payload.password))
    db.add(account)
    db.commit()
    token = create_auth_session(db, account_id=account.id)
    response = JSONResponse({"authenticated": True, "account": {"name": account.name, "email": account.email}})
    set_auth_cookie(response, token)
    return response


@router.post("/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    email = payload.email.strip().lower()
    account = db.query(Account).filter(Account.email == email).first()
    if not account or not account.is_active or not verify_password(payload.password, account.password_hash):
        return JSONResponse(status_code=401, content={"detail": "Incorrect email or password."})
    token = create_auth_session(db, account_id=account.id)
    response = JSONResponse({"authenticated": True, "account": {"name": account.name, "email": account.email}})
    set_auth_cookie(response, token)
    return response


@router.post("/demo")
def demo(db: Session = Depends(get_db)):
    token = create_auth_session(db, is_demo=True)
    response = JSONResponse({"authenticated": True, "demo": True})
    set_auth_cookie(response, token)
    return response


@router.get("/me")
def me(context=Depends(get_auth_context), db: Session = Depends(get_db)):
    if context is None:
        return JSONResponse(status_code=401, content={"authenticated": False})
    if context.is_demo:
        return {"authenticated": True, "demo": True}
    account = db.get(Account, context.account_id)
    return {"authenticated": True, "demo": False, "account": {"name": account.name, "email": account.email}}


@router.post("/logout")
def logout(response: Response, ai_interviewer_auth: str | None = Cookie(default=None), db: Session = Depends(get_db)):
    if ai_interviewer_auth:
        auth_session = db.get(AuthSession, ai_interviewer_auth)
        if auth_session:
            db.delete(auth_session)
            db.commit()
    response = JSONResponse({"authenticated": False})
    response.delete_cookie(AUTH_COOKIE)
    return response
