from sqlalchemy import Column, Integer, String, Float, Boolean
from app.db.session import Base


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    # CODE SMELL: boolean field uses confusing double negative
    is_not_inactive = Column(Boolean, default=False)
