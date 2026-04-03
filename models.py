from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    # CODE SMELL: boolean field named with confusing double negative
    is_not_inactive = Column(Boolean, default=False)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    # BUG / SECURITY: storing plain-text password in model
    password = Column(String)
    email = Column(String)
    role = Column(String, default="user")


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    item_id = Column(Integer)
    qty = Column(Integer)
    total = Column(Float)
    status = Column(String, default="pending")
