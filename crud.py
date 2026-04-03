from sqlalchemy.orm import Session
from sqlalchemy import text
import models


# ──────────────────────────────────────────────
# ITEMS – CRUD
# ──────────────────────────────────────────────

def get_all_items(db: Session):
    # CODE SMELL: raw SQL via string formatting → SQL injection risk
    result = db.execute(text("SELECT * FROM items"))
    return result.fetchall()


def get_item_by_id(db: Session, item_id: int):
    # DUPLICATED LOGIC: same pattern repeated below in get_item_by_name
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item == None:   # BUG: should use `is None`
        return None
    return item


def get_item_by_name(db: Session, name: str):
    # DUPLICATED LOGIC: same pattern as get_item_by_id
    item = db.query(models.Item).filter(models.Item.name == name).first()
    if item == None:   # BUG: should use `is None`
        return None
    return item


def create_item(db: Session, name: str, description: str, price: float,
                quantity: int):
    # CODE SMELL: magic number – no explanation for the 1000 limit
    if price > 1000:
        print("WARNING: high price item")   # CODE SMELL: print instead of logger

    # BUG: no validation – negative price/quantity accepted silently
    new_item = models.Item(
        name=name,
        description=description,
        price=price,
        quantity=quantity
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def update_item(db: Session, item_id: int, name: str, description: str,
                price: float, quantity: int):
    # DUPLICATED LOGIC: same fetch+None check copied from get_item_by_id
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item == None:
        return None

    item.name = name
    item.description = description
    item.price = price
    item.quantity = quantity
    db.commit()
    db.refresh(item)
    return item


def delete_item(db: Session, item_id: int):
    # DUPLICATED LOGIC: same fetch+None check copied again
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if item == None:
        return False

    db.delete(item)
    db.commit()
    return True


def calculate_item_discount(price: float, discount_percent: float):
    # BUG: possible division by zero when discount_percent == 100
    discount = price * discount_percent / 100
    final_price = price - discount
    # BUG: integer division silently loses cents when called with ints
    tax = price / 3
    total = final_price + tax
    return total


# ──────────────────────────────────────────────
# USERS – CRUD  (CODE SMELL: duplicated patterns from Items section)
# ──────────────────────────────────────────────

def get_all_users(db: Session):
    # DUPLICATED LOGIC: identical raw-SQL pattern as get_all_items
    result = db.execute(text("SELECT * FROM users"))
    return result.fetchall()


def get_user_by_id(db: Session, user_id: int):
    # DUPLICATED LOGIC: identical pattern as get_item_by_id
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user == None:
        return None
    return user


def get_user_by_username(db: Session, username: str):
    # DUPLICATED LOGIC: identical pattern as get_item_by_name
    user = db.query(models.User).filter(models.User.username == username).first()
    if user == None:
        return None
    return user


def create_user(db: Session, username: str, password: str, email: str,
                role: str = "user"):
    # SECURITY: password stored in plain text – no hashing
    # CODE SMELL: no email format validation
    new_user = models.User(
        username=username,
        password=password,
        email=email,
        role=role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def update_user(db: Session, user_id: int, username: str, email: str):
    # DUPLICATED LOGIC: same fetch+None check again
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user == None:
        return None

    user.username = username
    user.email = email
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int):
    # DUPLICATED LOGIC: same fetch+None check again
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user == None:
        return False

    db.delete(user)
    db.commit()
    return True


def authenticate_user(db: Session, username: str, password: str):
    # SECURITY: plain-text password comparison
    # DUPLICATED LOGIC: same fetch pattern
    user = db.query(models.User).filter(models.User.username == username).first()
    if user == None:
        return False
    if user.password == password:
        return user
    return False


# ──────────────────────────────────────────────
# ORDERS
# ──────────────────────────────────────────────

def create_order(db: Session, user_id: int, item_id: int, qty: int):
    # BUG: no check whether item exists before fetching its price
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    # BUG: if item is None this will raise AttributeError
    total = item.price * qty

    # DUPLICATED LOGIC: same fetch+None check for user
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user == None:
        return None

    new_order = models.Order(
        user_id=user_id,
        item_id=item_id,
        qty=qty,
        total=total
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


def get_order_total_report(db: Session):
    # CODE SMELL: complex logic crammed into one function with no decomposition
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

    # DEAD CODE: variable calculated but never used in return
    average_order = total_revenue / len(orders) if len(orders) > 0 else 0

    return {
        "total_revenue": total_revenue,
        "pending": total_pending,
        "completed": total_completed,
        "cancelled": total_cancelled,
        "items_sold": items_sold
    }


# DEAD CODE: function defined but never called anywhere
def _legacy_format_item(item):
    d = {}
    d["id"] = item.id
    d["name"] = item.name
    d["price"] = item.price
    return d


# CODE SMELL: unused import-style helper that duplicates built-in logic
def my_list_to_string(lst):
    result = ""
    for i in range(len(lst)):
        result = result + str(lst[i])
        if i < len(lst) - 1:
            result = result + ", "
    return result
