from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.session import get_db
from app.core.config import SECRET_KEY

router = APIRouter(tags=["stats"])


@router.get("/stats")
def stats(db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: manually re-fetches via raw SQL instead of reusing services
    items = db.execute(text("SELECT * FROM items")).fetchall()
    users = db.execute(text("SELECT * FROM users")).fetchall()
    orders = db.execute(text("SELECT * FROM orders")).fetchall()

    total_items = 0
    for i in items:                     # CODE SMELL: should use len()
        total_items = total_items + 1

    total_users = 0
    for u in users:                     # CODE SMELL: should use len()
        total_users = total_users + 1

    total_orders = 0
    for o in orders:                    # CODE SMELL: should use len()
        total_orders = total_orders + 1

    # DEAD CODE: computed but never returned
    secret_stats = SECRET_KEY + "_stats"

    return {
        "total_items": total_items,
        "total_users": total_users,
        "total_orders": total_orders,
    }
