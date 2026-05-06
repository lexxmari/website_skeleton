from fastapi import FastAPI
from app.api.health import router as health_router
from app.db.database import engine, Base
from app.models import product, order
from app.api.products import router as product_router
from app.api.orders import router as order_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(health_router)
app.include_router(product_router)
app.include_router(order_router)

@app.get("/")
def root():
    return { "hello": "world"}
