from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Boolean, Table
from sqlalchemy.orm import relationship
from database import Base
import datetime

# Промежуточная таблица для связи многие-ко-многим (Order <-> MenuItem)
order_items = Table(
    'order_items',
    Base.metadata,
    Column('order_id', Integer, ForeignKey('orders.id')),
    Column('menu_item_id', Integer, ForeignKey('menu_items.id'))
)

class Table(Base):
    __tablename__ = 'tables'

    id = Column(Integer, primary_key=True, index=True)
    number = Column(Integer, unique=True, nullable=False)
    seats = Column(Integer, nullable=False)
    is_available = Column(Boolean, default=True)

    orders = relationship("Order", back_populates="table")

class MenuItem(Base):
    __tablename__ = 'menu_items'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    category = Column(String)

    orders = relationship("Order", secondary=order_items, back_populates="items")

class Waiter(Base):
    __tablename__ = 'waiters'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    hire_date = Column(DateTime, default=datetime.datetime.utcnow)

    orders = relationship("Order", back_populates="waiter")

class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)
    table_id = Column(Integer, ForeignKey('tables.id'))
    waiter_id = Column(Integer, ForeignKey('waiters.id'), nullable=True)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    table = relationship("Table", back_populates="orders")
    waiter = relationship("Waiter", back_populates="orders")
    items = relationship("MenuItem", secondary=order_items, back_populates="orders")