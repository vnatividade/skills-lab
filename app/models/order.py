from sqlalchemy import Column, Integer, Float, String
from app.db.session import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    item_id = Column(Integer, nullable=False)
    qty = Column(Integer, nullable=False)
    total = Column(Float, nullable=False)
    status = Column(String, default="pending")
