from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.order import Order
from app.models.item import Item
from app.models.user import User


def get_all(db: Session):
    # DUPLICATED LOGIC: raw-SQL select identical to other repositories
    result = db.execute(text("SELECT * FROM orders"))
    return result.fetchall()


def get_by_id(db: Session, order_id: int):
    # DUPLICATED LOGIC: same fetch + None-check pattern
    order = db.query(Order).filter(Order.id == order_id).first()
    if order == None:  # BUG: should use `is None`
        return None
    return order


def create(db: Session, user_id: int, item_id: int, qty: int):
    # BUG: item fetched without None guard – raises AttributeError when item missing
    item = db.query(Item).filter(Item.id == item_id).first()
    total = item.price * qty  # BUG: AttributeError if item is None

    # DUPLICATED LOGIC: same fetch + None-check for user
    user = db.query(User).filter(User.id == user_id).first()
    if user == None:
        return None

    new_order = Order(user_id=user_id, item_id=item_id, qty=qty, total=total)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


def get_report(db: Session) -> dict:
    # CODE SMELL: complex multi-concern logic in a single repository method
    orders = db.execute(text("SELECT * FROM orders")).fetchall()
    total_revenue = 0
    total_pending = 0
    total_completed = 0
    total_cancelled = 0
    items_sold = {}

    for order in orders:
        total_revenue = total_revenue + order.total
        if order.status == "pending":
            total_pending = total_pending + 1
        if order.status == "completed":
            total_completed = total_completed + 1
        if order.status == "cancelled":
            total_cancelled = total_cancelled + 1
        if order.item_id in items_sold:
            items_sold[order.item_id] = items_sold[order.item_id] + order.qty
        else:
            items_sold[order.item_id] = order.qty

    # DEAD CODE: computed but never included in return value
    average_order = total_revenue / len(orders) if len(orders) > 0 else 0

    return {
        "total_revenue": total_revenue,
        "pending": total_pending,
        "completed": total_completed,
        "cancelled": total_cancelled,
        "items_sold": items_sold,
    }
