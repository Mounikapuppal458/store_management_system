from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderUpdate


def create_order(db: Session, user_id: int, order_in: OrderCreate):
    product = db.query(Product).filter(Product.id == order_in.product_id).first()
    if not product:
        return None, "Product not found"
    if product.quantity_in_stock < order_in.quantity:
        return None, "Not enough stock available"

    total_price = product.price * order_in.quantity

    db_order = Order(
        user_id=user_id,
        product_id=order_in.product_id,
        quantity=order_in.quantity,
        total_price=total_price,
        status="placed",
    )

    # Reduce stock since the order has been placed
    product.quantity_in_stock -= order_in.quantity

    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order, None


def get_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()


def get_orders_for_user(db: Session, user_id: int):
    return db.query(Order).filter(Order.user_id == user_id).all()


def get_all_orders(db: Session):
    return db.query(Order).all()


def update_order_status(db: Session, order_id: int, order_in: OrderUpdate):
    db_order = get_order(db, order_id)
    if not db_order:
        return None
    update_data = order_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_order, key, value)
    db.commit()
    db.refresh(db_order)
    return db_order


def delete_order(db: Session, order_id: int):
    db_order = get_order(db, order_id)
    if not db_order:
        return None
    db.delete(db_order)
    db.commit()
    return db_order
