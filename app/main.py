from fastapi import FastAPI

from app.routers import customers


app = FastAPI(title="JUMP Bank API", version="0.1.0")

app.include_router(customers.router, prefix="/api/v1")


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}
