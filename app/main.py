from fastapi import FastAPI
from app.api.v1.router import router
from app.db.session import engine, Base

# Import all models so SQLAlchemy can create the tables
from app.models import item, user, order  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Shop API – Microsserviço com bugs para SonarQube",
    version="1.0.0",
    description="CRUD de itens, usuários e pedidos com arquitetura em camadas",
)

app.include_router(router)
