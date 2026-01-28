from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50))
    last_name = Column(String(50))
    phone = Column(String(20))
    job = Column(String(50))
    email = Column(String(100))
    username = Column(String(50))
    status = Column(String(10))
    password = Column(String(500))
    role = Column(String(1))

class Category(Base):
    __tablename__ = "Category"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    img = Column(String())

    # relationship: Category -> Items
    items = relationship("Item", back_populates="category", cascade="all, delete")


class Item(Base):
    __tablename__ = "Item"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String())
    location = Column(String())
    uuid = Column(String())
    status = Column(String())
    type = Column(String())
    manufacturer = Column(String())
    model = Column(String())
    serial_number = Column(String())

    # Foreign Key
    category_id = Column(Integer, ForeignKey("Category.id"))

    # relationship: Item -> Category
    category = relationship("Category", back_populates="items")
