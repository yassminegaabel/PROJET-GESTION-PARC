from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine, SessionLocal
from models import User
from schemas import UserCreate, UserUpdate, UserWithoutPassword, UserWithPassword
from user_controller import router as user_router
from category_controller import router as category_router
from items_controller import router as items_router


# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Management API")

# Allow Angular frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Replace with your Angular app URL
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, PUT, DELETE, OPTIONS
    allow_headers=["*"],
)

# ---------- HOME ----------
@app.get("/")
def home():
    return {"message": "FastAPI + PostgreSQL is working 🚀"}
# ---------- USER ROUTES ----------
# Include user routes
app.include_router(user_router)
# ---------- CATEGORY ROUTES ----------
# Include category routes
app.include_router(category_router)
# ---------- ITEMS ROUTES ----------
# Include items routes
app.include_router(items_router)
