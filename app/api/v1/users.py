from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserCreate, UserUpdate
from app.services import user_service
from app.core.config import SECRET_KEY

# CODE SMELL: unused imports
import re
import hashlib

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/")
def list_users(db: Session = Depends(get_db)):
    return user_service.list_users(db)


@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    user = user_service.get_user(db, user_id)
    if user == None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("/")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # BUG: no duplicate-username check; will raise DB IntegrityError unhandled
    return user_service.create_user(
        db, payload.username, payload.password, payload.email, payload.role
    )


@router.put("/{user_id}")
def update_user(user_id: int, payload: UserUpdate,
                db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    user = user_service.update_user(db, user_id, payload.username, payload.email)
    if user == None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = user_service.delete_user(db, user_id)
    if success == False:  # BUG: should use `not success`
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}


@router.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    # SECURITY: credentials in query params (visible in URL and server logs)
    user = user_service.authenticate(db, username, password)
    if user == False:  # BUG: should use `not user`
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # CODE SMELL: returns the global SECRET_KEY in the response body
    return {"message": "Login successful", "token": SECRET_KEY, "user_id": user.id}
