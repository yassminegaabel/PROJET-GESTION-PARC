from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Category
from schemas import CategoryBase, CategoryCreate, CategoryUpdate, CategoryWithoutItems, CategoryWithItems


router = APIRouter(tags=["Categories"])


# ---------- CREATE CATEGORY ----------
@router.post("/categories", response_model=CategoryWithoutItems)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    new_category = Category(**category.dict())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

# ---------- CREATE ALL CATEGORIES ----------
@router.post("/categories/all", response_model=list[CategoryWithoutItems])
def create_categories(categories: list[CategoryCreate], db: Session = Depends(get_db)):
    db_categories = [Category(**category.dict()) for category in categories]
    db.add_all(db_categories)
    db.commit()
    for category in db_categories:
        db.refresh(category)
    return db_categories

# ---------- GET ALL CATEGORIES ----------
@router.get("/categories", response_model=list[CategoryWithoutItems])
def read_categories(db: Session = Depends(get_db)):
    return db.query(Category).order_by(Category.name).all()


# ---------- GET CATEGORY BY ID ----------
@router.get("/categories/{category_id}", response_model=CategoryBase)
def read_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


# ---------- UPDATE CATEGORY ----------
@router.put("/categories/{category_id}", response_model=CategoryBase)
def update_category(category_id: int, updated_category: CategoryBase, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    for key, value in updated_category.dict(exclude_unset=True).items():
        setattr(category, key, value)

    db.commit()
    db.refresh(category)
    return category


# ---------- DELETE CATEGORY ----------
@router.delete("/categories/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()
    return {"message": "Category deleted successfully"}