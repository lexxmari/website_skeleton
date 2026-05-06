from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.schemas.order import OrderCreate, OrderResponse

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    total_amount = 0
    order_items = []

    for item in order.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()

        if not product:
            continue  # TO BE COMPLETED error handling

        item_total = product.price * item.quantity
        total_amount += item_total

        order_items.append({
            "product_id": product.id,
            "quantity": item.quantity,
            "price": product.price
        })

    db_order = Order(total_amount=total_amount)

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    for item in order_items:
        db_item = OrderItem(
            order_id=db_order.id,
            product_id=item["product_id"],
            quantity=item["quantity"],
            price=item["price"]
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_order)

    return db_order
