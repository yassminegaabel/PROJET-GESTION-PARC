from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Item
from schemas import ItemCreate, ItemResponse


router = APIRouter(tags=["Items"])


# ---------- CREATE Items ----------
@router.post("/items/", response_model=ItemResponse)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
# ---------- CREATE ALL Items ----------
@router.post("/items/all", response_model=list[ItemResponse])
def create_items(items: list[ItemCreate], db: Session = Depends(get_db)):
    db_items = [Item(**item.dict()) for item in items]
    db.add_all(db_items)
    db.commit()
    for item in db_items:
        db.refresh(item)
    return db_items
# ---------- READ Items ----------
@router.get("/items/{item_id}", response_model=ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item
# ---------- READ ALL Items ----------
@router.get("/items/", response_model=list[ItemResponse])
def read_items(db: Session = Depends(get_db)):
    return db.query(Item).all()
# ---------- DELETE Items ----------
@router.delete("/items/{item_id}")          
def delete_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {"detail": "Item deleted"}
    

# ---------- UPDATE Items ----------
@router.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item


#---------READ ItemS BY CATEGORY ID ----------
@router.get("/items/category/{category_id}", response_model=list[ItemResponse])
def read_items_by_category(category_id: int, db: Session = Depends(get_db)):
    return db.query(Item).filter(Item.category_id == category_id).all()





