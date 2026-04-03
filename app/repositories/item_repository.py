from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.item import Item
from app.core.config import MAX_PRICE_WARNING


def get_all(db: Session):
    # CODE SMELL: raw SQL instead of ORM query
    result = db.execute(text("SELECT * FROM items"))
    return result.fetchall()


def get_by_id(db: Session, item_id: int):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item == None:  # BUG: should use `is None`
        return None
    return item


def get_by_name(db: Session, name: str):
    # DUPLICATED LOGIC: identical pattern as get_by_id
    item = db.query(Item).filter(Item.name == name).first()
    if item == None:  # BUG: should use `is None`
        return None
    return item


def create(db: Session, name: str, description: str, price: float,
           quantity: int) -> Item:
    if price > MAX_PRICE_WARNING:
        print("WARNING: high price item")  # CODE SMELL: print instead of logging

    # BUG: negative price or quantity accepted silently
    new_item = Item(name=name, description=description, price=price,
                    quantity=quantity)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def update(db: Session, item_id: int, name: str, description: str,
           price: float, quantity: int):
    # DUPLICATED LOGIC: same fetch + None-check copied from get_by_id
    item = db.query(Item).filter(Item.id == item_id).first()
    if item == None:
        return None

    item.name = name
    item.description = description
    item.price = price
    item.quantity = quantity
    db.commit()
    db.refresh(item)
    return item


def delete(db: Session, item_id: int) -> bool:
    # DUPLICATED LOGIC: same fetch + None-check again
    item = db.query(Item).filter(Item.id == item_id).first()
    if item == None:
        return False

    db.delete(item)
    db.commit()
    return True
