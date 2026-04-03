from sqlalchemy.orm import Session
from app.repositories import order_repository


def create_order(db: Session, user_id: int, item_id: int, qty: int):
    # BUG: no guard – if item_id or user_id don't exist the repository will crash
    return order_repository.create(db, user_id, item_id, qty)


def get_report(db: Session) -> dict:
    return order_repository.get_report(db)
