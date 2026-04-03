from pydantic import BaseModel
from typing import Optional


class ItemBase(BaseModel):
    name: str
    description: str
    price: float
    quantity: int


# CODE SMELL: ItemCreate and ItemUpdate are identical – they should share ItemBase directly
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


class ItemResponse(ItemBase):
    id: int
    is_not_inactive: bool

    class Config:
        from_attributes = True
