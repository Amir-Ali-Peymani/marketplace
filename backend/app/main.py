"""FastAPI entry point. Run with:  uvicorn app.main:app --reload"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import FRONTEND_ORIGIN
from app.routers import products

app = FastAPI(title="Marketplace API", version="0.1.0")

# Lets the Vue dev server (another port = another "origin") call the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
