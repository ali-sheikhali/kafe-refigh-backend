from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.users.routes import router as users_router
from app.categories.routes import router as categories_router
from app.products.routes import router as products_router
from app.orders.routes import router as orders_router
from app.orderItems.routes import router as order_items_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up")
    yield
    print("Shutting down")


app = FastAPI(lifespan=lifespan)

app.include_router(users_router)
app.include_router(categories_router)
app.include_router(products_router)
app.include_router(orders_router)
app.include_router(order_items_router)
