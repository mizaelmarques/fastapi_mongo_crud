from fastapi import FastAPI
from app.routers import health, items

app = FastAPI(title="FastAPI + Docker + MongoDB CRUD",
              version="0.1.0")

app.include_router(health.router)
app.include_router(items.router)

@app.get("/")
def read_root():
    return {"message": "Hello APP with MongoDB!"}
