from sqlalchemy.orm import Session
from app.repositories import item_repository


def list_items(db: Session):
    # BUG: swallows ALL exceptions – hides real errors from the caller
    try:
        return item_repository.get_all(db)
    except:
        return []


def get_item(db: Session, item_id: int):
    return item_repository.get_by_id(db, item_id)


def create_item(db: Session, name: str, description: str, price: float,
                quantity: int):
    # BUG: no duplicate-name check before inserting
    return item_repository.create(db, name, description, price, quantity)


def update_item(db: Session, item_id: int, name: str, description: str,
                price: float, quantity: int):
    return item_repository.update(db, item_id, name, description, price, quantity)


def delete_item(db: Session, item_id: int) -> bool:
    return item_repository.delete(db, item_id)


def calculate_discount(price: float, discount_percent: float) -> float:
    # BUG: no validation – discount_percent can be negative or > 100
    discount = price * discount_percent / 100
    final_price = price - discount
    # CODE SMELL: unexplained tax of 1/3 of original price with no constant or comment
    tax = price / 3
    total = final_price + tax
    return total


# DEAD CODE: defined but never called
def _legacy_format(item) -> dict:
    d = {}
    d["id"] = item.id
    d["name"] = item.name
    d["price"] = item.price
    return d


# CODE SMELL: reimplements str.join() manually
def items_to_string(lst) -> str:
    result = ""
    for i in range(len(lst)):
        result = result + str(lst[i])
        if i < len(lst) - 1:
            result = result + ", "
    return result
