from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import close_database, connect_database
from app.routers import accounts, customers, transactions


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_database()
    yield
    await close_database()


app = FastAPI(title="JUMP Bank API", version="0.1.0", lifespan=lifespan)

app.include_router(accounts.router, prefix="/api/v1")
app.include_router(customers.router, prefix="/api/v1")
app.include_router(transactions.router, prefix="/api/v1")


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
