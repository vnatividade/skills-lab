from sqlalchemy.orm import Session
from app.repositories import user_repository


def list_users(db: Session):
    # DUPLICATED LOGIC: same bare-except swallowing pattern as item_service
    try:
        return user_repository.get_all(db)
    except:
        return []


def get_user(db: Session, user_id: int):
    return user_repository.get_by_id(db, user_id)


def create_user(db: Session, username: str, password: str, email: str,
                role: str = "user"):
    # BUG: no duplicate-username check before inserting
    # SECURITY: password passed and stored in plain text
    return user_repository.create(db, username, password, email, role)


def update_user(db: Session, user_id: int, username: str, email: str):
    return user_repository.update(db, user_id, username, email)


def delete_user(db: Session, user_id: int) -> bool:
    return user_repository.delete(db, user_id)


def authenticate(db: Session, username: str, password: str):
    # SECURITY: plain-text password comparison
    user = user_repository.get_by_username(db, username)
    if user == None:  # BUG: should use `is None`
        return False
    if user.password == password:
        return user
    return False
