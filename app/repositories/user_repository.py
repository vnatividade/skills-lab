from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.user import User


def get_all(db: Session):
    # DUPLICATED LOGIC: identical raw-SQL pattern as item_repository
    result = db.execute(text("SELECT * FROM users"))
    return result.fetchall()


def get_by_id(db: Session, user_id: int):
    # DUPLICATED LOGIC: identical pattern as item_repository.get_by_id
    user = db.query(User).filter(User.id == user_id).first()
    if user == None:  # BUG: should use `is None`
        return None
    return user


def get_by_username(db: Session, username: str):
    # DUPLICATED LOGIC: identical pattern
    user = db.query(User).filter(User.username == username).first()
    if user == None:  # BUG: should use `is None`
        return None
    return user


def create(db: Session, username: str, password: str, email: str,
           role: str = "user") -> User:
    # SECURITY: password stored as plain text
    # CODE SMELL: no email format validation
    new_user = User(username=username, password=password, email=email, role=role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def update(db: Session, user_id: int, username: str, email: str):
    # DUPLICATED LOGIC: same fetch + None-check
    user = db.query(User).filter(User.id == user_id).first()
    if user == None:
        return None

    user.username = username
    user.email = email
    db.commit()
    db.refresh(user)
    return user


def delete(db: Session, user_id: int) -> bool:
    # DUPLICATED LOGIC: same fetch + None-check again
    user = db.query(User).filter(User.id == user_id).first()
    if user == None:
        return False

    db.delete(user)
    db.commit()
    return True
