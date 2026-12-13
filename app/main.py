from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.users.routes import router as users_router
from app.categories.routes import router as categories_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up")
    yield
    print("Shutting down")


app = FastAPI(lifespan=lifespan)

app.include_router(users_router)
app.include_router(categories_router)
