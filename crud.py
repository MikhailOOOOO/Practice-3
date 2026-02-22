from sqlalchemy.orm import Session
import models, schemas

# ----- Столики -----
def get_tables(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Table).offset(skip).limit(limit).all()

def create_table(db: Session, table: schemas.TableCreate):
    db_table = models.Table(**table.dict())
    db.add(db_table)
    db.commit()
    db.refresh(db_table)
    return db_table

# ----- Меню -----
def get_menu_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.MenuItem).offset(skip).limit(limit).all()

def create_menu_item(db: Session, item: schemas.MenuItemCreate):
    db_item = models.MenuItem(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# ----- Официанты -----
def get_waiters(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Waiter).offset(skip).limit(limit).all()

def create_waiter(db: Session, waiter: schemas.WaiterCreate):
    db_waiter = models.Waiter(**waiter.dict())
    db.add(db_waiter)
    db.commit()
    db.refresh(db_waiter)
    return db_waiter

def get_waiter(db: Session, waiter_id: int):
    return db.query(models.Waiter).filter(models.Waiter.id == waiter_id).first()

def delete_waiter(db: Session, waiter_id: int):
    db_waiter = get_waiter(db, waiter_id)
    if db_waiter:
        db.delete(db_waiter)
        db.commit()
    return db_waiter

# ----- Заказы -----
def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Order).offset(skip).limit(limit).all()

def create_order(db: Session, order: schemas.OrderCreate):
    items = db.query(models.MenuItem).filter(models.MenuItem.id.in_(order.items_ids)).all()
    db_order = models.Order(
        table_id=order.table_id,
        status=order.status,
        waiter_id=order.waiter_id,
        items=items
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def update_order_status(db: Session, order_id: int, status: str):
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if order:
        order.status = status
        db.commit()
        db.refresh(order)
    return order