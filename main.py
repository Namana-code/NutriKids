import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.database.db import SessionLocal, init_db
from app.routes import activities, auth, children, dashboard, health, meals, nutrition, plate
from app.services.seed_data import seed_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize SQLite tables and seed educational/demo records on startup."""
    init_db()
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="NutriKids – Smart Anganwadi Nutrition & Health Awareness API",
    description="Backend API for child nutrition awareness, local Indian foods, meal planning, and Anganwadi worker dashboard.",
    version="1.0.0",
    lifespan=lifespan,
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected server error occurred. Please check your request."},
    )


app.include_router(health.router)
app.include_router(auth.router)
app.include_router(children.router)
app.include_router(nutrition.router)
app.include_router(plate.router)
app.include_router(meals.router)
app.include_router(activities.router)
app.include_router(dashboard.router)
