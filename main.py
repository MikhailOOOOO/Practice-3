from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import SessionLocal, engine

# Создание таблиц в БД (если их нет)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cafe API")

# Dependency для получения сессии БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ----- методы для столиков -----
@app.post("/tables/", response_model=schemas.Table)
def create_table(table: schemas.TableCreate, db: Session = Depends(get_db)):
    return crud.create_table(db, table)

@app.get("/tables/", response_model=List[schemas.Table])
def read_tables(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_tables(db, skip, limit)

# ----- методы для меню -----
@app.post("/menu/", response_model=schemas.MenuItem)
def create_menu_item(item: schemas.MenuItemCreate, db: Session = Depends(get_db)):
    return crud.create_menu_item(db, item)

@app.get("/menu/", response_model=List[schemas.MenuItem])
def read_menu(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_menu_items(db, skip, limit)

# ----- методы для официантов -----
@app.post("/waiters/", response_model=schemas.Waiter)
def create_waiter(waiter: schemas.WaiterCreate, db: Session = Depends(get_db)):
    return crud.create_waiter(db, waiter)

@app.get("/waiters/", response_model=List[schemas.Waiter])
def read_waiters(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_waiters(db, skip, limit)

@app.get("/waiters/{waiter_id}", response_model=schemas.Waiter)
def read_waiter(waiter_id: int, db: Session = Depends(get_db)):
    db_waiter = crud.get_waiter(db, waiter_id)
    if db_waiter is None:
        raise HTTPException(status_code=404, detail="Waiter not found")
    return db_waiter

@app.delete("/waiters/{waiter_id}", response_model=schemas.Waiter)
def delete_waiter(waiter_id: int, db: Session = Depends(get_db)):
    db_waiter = crud.delete_waiter(db, waiter_id)
    if db_waiter is None:
        raise HTTPException(status_code=404, detail="Waiter not found")
    return db_waiter

# ----- методы для заказов -----
@app.post("/orders/", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    # Можно добавить проверку существования столика и официанта
    return crud.create_order(db, order)

@app.get("/orders/", response_model=List[schemas.Order])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_orders(db, skip, limit)

@app.patch("/orders/{order_id}/status", response_model=schemas.Order)
def update_order_status(order_id: int, status: str, db: Session = Depends(get_db)):
    order = crud.update_order_status(db, order_id, status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order