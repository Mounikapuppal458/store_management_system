from sqlalchemy.orm import Session

from app.models.warehouse import Warehouse
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate


def create_warehouse_entry(db: Session, warehouse_in: WarehouseCreate):
    db_warehouse = Warehouse(**warehouse_in.model_dump())
    db.add(db_warehouse)
    db.commit()
    db.refresh(db_warehouse)
    return db_warehouse


def get_warehouse_entry(db: Session, warehouse_id: int):
    return db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()


def get_all_warehouse_entries(db: Session):
    return db.query(Warehouse).all()


def update_warehouse_entry(db: Session, warehouse_id: int, warehouse_in: WarehouseUpdate):
    db_warehouse = get_warehouse_entry(db, warehouse_id)
    if not db_warehouse:
        return None
    update_data = warehouse_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_warehouse, key, value)
    db.commit()
    db.refresh(db_warehouse)
    return db_warehouse


def delete_warehouse_entry(db: Session, warehouse_id: int):
    db_warehouse = get_warehouse_entry(db, warehouse_id)
    if not db_warehouse:
        return None
    db.delete(db_warehouse)
    db.commit()
    return db_warehouse
