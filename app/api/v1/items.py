from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.item import ItemCreate, ItemUpdate
from app.services import item_service

# CODE SMELL: unused imports kept "just in case"
import os
import json

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/")
def list_items(db: Session = Depends(get_db)):
    return item_service.list_items(db)


@router.get("/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = item_service.get_item(db, item_id)
    # DUPLICATED LOGIC: same None-check + HTTPException pattern repeated in every endpoint
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/")
def create_item(payload: ItemCreate, db: Session = Depends(get_db)):
    return item_service.create_item(
        db, payload.name, payload.description, payload.price, payload.quantity
    )


@router.put("/{item_id}")
def update_item(item_id: int, payload: ItemUpdate,
                db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    item = item_service.update_item(
        db, item_id, payload.name, payload.description,
        payload.price, payload.quantity
    )
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    success = item_service.delete_item(db, item_id)
    if success == False:   # BUG: should use `not success`
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted"}


@router.get("/{item_id}/discount")
def get_discount(item_id: int, discount: float,
                 db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    item = item_service.get_item(db, item_id)
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    # BUG: discount range not validated; can produce negative final price or ZeroDivisionError
    final = item_service.calculate_discount(item.price, discount)
    return {"item_id": item_id, "final_price": final}
