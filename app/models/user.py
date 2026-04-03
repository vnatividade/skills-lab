from sqlalchemy import Column, Integer, String
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    # SECURITY: plain-text password column – no hashing
    password = Column(String, nullable=False)
    email = Column(String)
    role = Column(String, default="user")
