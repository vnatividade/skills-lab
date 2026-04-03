from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
import models
import crud
from database import engine, get_db, SECRET_KEY

# CODE SMELL: unused import kept "just in case"
import os
import json
import re

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Shop API – com bugs para SonarQube")


# ──────────────────────────────────────────────
# Schemas  (CODE SMELL: defined inline instead of a separate schemas.py)
# ──────────────────────────────────────────────

class ItemCreate(BaseModel):
    name: str
    description: str
    price: float
    quantity: int


class ItemUpdate(BaseModel):
    name: str
    description: str
    price: float
    quantity: int


# CODE SMELL: ItemCreate and ItemUpdate are identical – should share a base
class UserCreate(BaseModel):
    username: str
    password: str   # SECURITY: password sent/stored in plain text
    email: str
    role: Optional[str] = "user"


class UserUpdate(BaseModel):
    username: str
    email: str


class OrderCreate(BaseModel):
    user_id: int
    item_id: int
    qty: int


# ──────────────────────────────────────────────
# ITEMS endpoints
# ──────────────────────────────────────────────

@app.get("/items")
def list_items(db: Session = Depends(get_db)):
    # BUG: swallows ALL exceptions – hides real errors
    try:
        items = crud.get_all_items(db)
        return items
    except:
        return []


@app.get("/items/{item_id}")
def read_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item_by_id(db, item_id)
    # DUPLICATED LOGIC: same None-check + HTTPException pattern repeated in every endpoint
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items")
def create_item(payload: ItemCreate, db: Session = Depends(get_db)):
    # BUG: no duplicate-name validation before inserting
    item = crud.create_item(
        db,
        payload.name,
        payload.description,
        payload.price,
        payload.quantity
    )
    return item


@app.put("/items/{item_id}")
def update_item(item_id: int, payload: ItemUpdate,
                db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException as read_item
    item = crud.update_item(
        db, item_id,
        payload.name,
        payload.description,
        payload.price,
        payload.quantity
    )
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException pattern
    success = crud.delete_item(db, item_id)
    if success == False:   # BUG: should use `not success`
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted"}


@app.get("/items/{item_id}/discount")
def get_discount(item_id: int, discount: float,
                 db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException pattern
    item = crud.get_item_by_id(db, item_id)
    if item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    # BUG: passes discount directly without validating 0–100 range;
    #      calculate_item_discount can divide by zero or return negative price
    final = crud.calculate_item_discount(item.price, discount)
    return {"item_id": item_id, "final_price": final}


# ──────────────────────────────────────────────
# USERS endpoints  (CODE SMELL: copy-paste of Items pattern)
# ──────────────────────────────────────────────

@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same bare-except swallowing pattern as list_items
    try:
        users = crud.get_all_users(db)
        return users
    except:
        return []


@app.get("/users/{user_id}")
def read_user(user_id: int, db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    user = crud.get_user_by_id(db, user_id)
    if user == None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # BUG: no duplicate-username validation before inserting
    # SECURITY: password stored in plain text
    user = crud.create_user(
        db,
        payload.username,
        payload.password,
        payload.email,
        payload.role
    )
    return user


@app.put("/users/{user_id}")
def update_user(user_id: int, payload: UserUpdate,
                db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same None-check + HTTPException
    user = crud.update_user(db, user_id, payload.username, payload.email)
    if user == None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: same pattern
    success = crud.delete_user(db, user_id)
    if success == False:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}


@app.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    # SECURITY: credentials in query params (visible in URL / logs)
    user = crud.authenticate_user(db, username, password)
    if user == False:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # CODE SMELL: returns SECRET_KEY directly in the response body
    return {"message": "Login successful", "token": SECRET_KEY, "user_id": user.id}


# ──────────────────────────────────────────────
# ORDERS endpoints
# ──────────────────────────────────────────────

@app.post("/orders")
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    # BUG: no guard – if item_id doesn't exist, crud.create_order crashes
    order = crud.create_order(db, payload.user_id, payload.item_id, payload.qty)
    if order == None:
        raise HTTPException(status_code=400, detail="Could not create order")
    return order


@app.get("/orders/report")
def order_report(db: Session = Depends(get_db)):
    # BUG: if orders table is empty, get_order_total_report raises ZeroDivisionError
    #      (average_order calc in crud) – but that line is dead code so it
    #      doesn't actually crash; kept here for SonarQube to flag the dead var
    report = crud.get_order_total_report(db)
    return report


# ──────────────────────────────────────────────
# Utility endpoint – CODE SMELL: business logic inside route handler
# ──────────────────────────────────────────────

@app.get("/stats")
def stats(db: Session = Depends(get_db)):
    # DUPLICATED LOGIC: manually re-fetching all items/users instead of reusing crud
    items = db.execute(__import__("sqlalchemy").text("SELECT * FROM items")).fetchall()
    users = db.execute(__import__("sqlalchemy").text("SELECT * FROM users")).fetchall()
    orders = db.execute(__import__("sqlalchemy").text("SELECT * FROM orders")).fetchall()

    total_items = 0
    for i in items:
        total_items = total_items + 1   # CODE SMELL: should use len()

    total_users = 0
    for u in users:
        total_users = total_users + 1   # CODE SMELL: should use len()

    total_orders = 0
    for o in orders:
        total_orders = total_orders + 1 # CODE SMELL: should use len()

    # DEAD CODE: computed but not returned
    secret_stats = SECRET_KEY + "_stats"

    return {
        "total_items": total_items,
        "total_users": total_users,
        "total_orders": total_orders
    }
