from fastapi import FastAPI

from app.routers import accounts, customers, transactions


app = FastAPI(title="JUMP Bank API", version="0.1.0")

app.include_router(accounts.router, prefix="/api/v1")
app.include_router(customers.router, prefix="/api/v1")
app.include_router(transactions.router, prefix="/api/v1")


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
