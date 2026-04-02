from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import LoginData, UserCreate, UserUpdate, UserWithoutPassword, UserWithPassword

router = APIRouter(tags=["Users"])


# ---------- CREATE USER ----------
@router.post("/users", response_model=UserWithoutPassword)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# ---------- GET ALL USERS ----------
@router.get("/users", response_model=list[UserWithoutPassword])
def read_users(db: Session = Depends(get_db)):
    return db.query(User).order_by(User.id).all()


# ---------- GET USER BY ID ----------
@router.get("/users/{user_id}", response_model=UserWithPassword)
def read_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# ---------- UPDATE USER ----------
@router.put("/users/{user_id}", response_model=UserWithoutPassword)
def update_user(user_id: int, updated_user: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    for key, value in updated_user.dict(exclude_unset=True).items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user


# ---------- DELETE USER ----------
@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return plain_password == hashed_password
    #return pwd_context.verify(plain_password, hashed_password)


@router.post("/login")
def login(data: LoginData, db: Session = Depends(get_db)):
    user: User = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not data.password == user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role,
    }