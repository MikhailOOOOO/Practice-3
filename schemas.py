from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# ----- Столики -----
class TableBase(BaseModel):
    number: int
    seats: int
    is_available: bool = True

class TableCreate(TableBase):
    pass

class Table(TableBase):
    id: int
    class Config:
        orm_mode = True

# ----- Меню -----
class MenuItemBase(BaseModel):
    name: str
    price: float
    category: Optional[str] = None

class MenuItemCreate(MenuItemBase):
    pass

class MenuItem(MenuItemBase):
    id: int
    class Config:
        orm_mode = True

# ----- Официанты -----
class WaiterBase(BaseModel):
    name: str

class WaiterCreate(WaiterBase):
    pass

class Waiter(WaiterBase):
    id: int
    hire_date: datetime
    class Config:
        orm_mode = True

# ----- Заказы -----
class OrderBase(BaseModel):
    table_id: int
    status: str = "pending"
    waiter_id: Optional[int] = None

class OrderCreate(OrderBase):
    items_ids: List[int]

class Order(OrderBase):
    id: int
    created_at: datetime
    items: List[MenuItem] = []
    waiter: Optional[Waiter] = None
    class Config:
        orm_mode = True