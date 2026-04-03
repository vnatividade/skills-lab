from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.order import OrderCreate
from app.services import order_service

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/")
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    # BUG: no guard – if item_id or user_id are invalid the service will crash with AttributeError
    order = order_service.create_order(db, payload.user_id, payload.item_id, payload.qty)
    if order == None:  # BUG: should use `is None`
        raise HTTPException(status_code=400, detail="Could not create order")
    return order


@router.get("/report")
def order_report(db: Session = Depends(get_db)):
    return order_service.get_report(db)
