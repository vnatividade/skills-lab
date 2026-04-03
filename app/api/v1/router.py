from fastapi import APIRouter
from app.api.v1 import items, users, orders, stats

router = APIRouter()
router.include_router(items.router)
router.include_router(users.router)
router.include_router(orders.router)
router.include_router(stats.router)
