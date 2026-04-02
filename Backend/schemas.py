from typing import Optional
from pydantic import BaseModel

class UserBase(BaseModel):
    first_name: str
    last_name: str
    phone: str
    job: str
    username: str
    email: str
    username: str
    status: str
    role: str

class UserCreate(UserBase):
    password: str

class UserWithoutPassword(UserBase):
    id: int
    class Config:
        orm_mode = True
        
class UserWithPassword(UserBase):
    id: int
    password: str
    class Config:
        orm_mode = True

# ---------- UPDATE ----------
class UserUpdate(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    phone: Optional[str]
    job: Optional[str]
    email: Optional[str]
    username: Optional[str]
    status: Optional[str]
    password: Optional[str]
    role: Optional[str]

class UserNames(BaseModel):
    first_name: str
    last_name: str

class CategoryBase(BaseModel):
    name: str
    img: Optional[str] = None
    class Config:
        orm_mode = True
class CategoryCreate(CategoryBase):
    pass
class CategoryUpdate(BaseModel):
    name: Optional[str]
    img: Optional[str]

class CategoryWithoutItems(CategoryBase):
    id: int
    class Config:
        orm_mode = True

class CategoryWithItems(CategoryBase):
    id: int
    class Config:
        orm_mode = True

# ---------- ITEM SCHEMAS ----------
class ItemBase(BaseModel):
    name: str 
    location: str
    uuid: str
    type: str
    manufacturer: str
    model: str
    serial_number: str
    status: str
    category_id: int
    class Config:
        orm_mode = True
class ItemCreate(ItemBase):
    pass
class ItemResponse(ItemBase):
    id: int
    class Config:
        orm_mode = True


class LoginData(BaseModel):
    email: str
    password: str

class UserIdRequest(BaseModel):
    id: int