from pydantic import BaseModel


class OrderCreate(BaseModel):
    user_id: int
    item_id: int
    qty: int


class OrderResponse(BaseModel):
    id: int
    user_id: int
    item_id: int
    qty: int
    total: float
    status: str

    class Config:
        from_attributes = True
