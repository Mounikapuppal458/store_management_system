from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.api.v1.auth_utils import get_current_user, require_role

from app.schemas.product import ProductCreate, ProductUpdate, ProductOut
from app.schemas.order import OrderCreate, OrderUpdate, OrderOut
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate, WarehouseOut

from app.repository import product as product_repo
from app.repository import order as order_repo
from app.repository import warehouse as warehouse_repo

router = APIRouter(prefix="/api/v1/store", tags=["Store"])


# ---------------- PRODUCT (Catalog Service) ----------------

@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    return product_repo.create_product(db, product_in)


@router.get("/products", response_model=List[ProductOut])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # Public endpoint - anyone (even logged out) can browse the catalog
    return product_repo.get_all_products(db, skip, limit)


@router.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = product_repo.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.put("/products/{product_id}", response_model=ProductOut)
def update_product(
    product_id: int,
    product_in: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    product = product_repo.update_product(db, product_id, product_in)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin")),
):
    product = product_repo.delete_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return None


# ---------------- ORDER (Order Service) ----------------

@router.post("/orders", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def place_order(
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    order, error = order_repo.create_order(db, current_user.id, order_in)
    if error:
        raise HTTPException(status_code=400, detail=error)
    return order


@router.get("/orders/me", response_model=List[OrderOut])
def my_orders(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return order_repo.get_orders_for_user(db, current_user.id)


@router.get("/orders", response_model=List[OrderOut])
def list_all_orders(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    return order_repo.get_all_orders(db)


@router.get("/orders/{order_id}", response_model=OrderOut)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    order = order_repo.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.user_id != current_user.id and current_user.role not in ("admin", "employee"):
        raise HTTPException(status_code=403, detail="Not allowed to view this order")
    return order


@router.put("/orders/{order_id}", response_model=OrderOut)
def update_order(
    order_id: int,
    order_in: OrderUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    order = order_repo.update_order_status(db, order_id, order_in)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin")),
):
    order = order_repo.delete_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return None


# ---------------- WAREHOUSE (Warehouse Service) ----------------

@router.post("/warehouses", response_model=WarehouseOut, status_code=status.HTTP_201_CREATED)
def create_warehouse_entry(
    warehouse_in: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    return warehouse_repo.create_warehouse_entry(db, warehouse_in)


@router.get("/warehouses", response_model=List[WarehouseOut])
def list_warehouse_entries(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    return warehouse_repo.get_all_warehouse_entries(db)


@router.get("/warehouses/{warehouse_id}", response_model=WarehouseOut)
def get_warehouse_entry(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    entry = warehouse_repo.get_warehouse_entry(db, warehouse_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Warehouse entry not found")
    return entry


@router.put("/warehouses/{warehouse_id}", response_model=WarehouseOut)
def update_warehouse_entry(
    warehouse_id: int,
    warehouse_in: WarehouseUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin", "employee")),
):
    entry = warehouse_repo.update_warehouse_entry(db, warehouse_id, warehouse_in)
    if not entry:
        raise HTTPException(status_code=404, detail="Warehouse entry not found")
    return entry


@router.delete("/warehouses/{warehouse_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_warehouse_entry(
    warehouse_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin")),
):
    entry = warehouse_repo.delete_warehouse_entry(db, warehouse_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Warehouse entry not found")
    return None
