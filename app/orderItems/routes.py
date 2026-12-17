from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.orderItems.models import OrderItemsModel
from app.orderItems.schemas import * 
from app.core.security import get_current_user
from app.products.models import ProductsModel
from app.orders.models import OrdersModel

router = APIRouter(tags=["order_items"], prefix="/order_items")


# ---------------------------------------------------------------------------- #
#                       Get one order with all its items                       #
# ---------------------------------------------------------------------------- #
@router.get("/{order_id}", response_model=list[OrderItemsResponseSchema])
def read_order_items(order_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    order_items = db.query(OrderItemsModel).filter(OrderItemsModel.order_id == order_id).all()

    if not order_items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order items not found"
        )
    
    return order_items


# ---------------------------------------------------------------------------- #
#                              add new order items                             #
# ---------------------------------------------------------------------------- #
@router.post("/")
def create_order_items(
    request: OrderItemsCreateSchema,
    db: Session = Depends(get_db)
):

    # -------------------------------- Check order ------------------------------- #
    order = db.query(OrdersModel).filter(
        OrdersModel.id == request.order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    created_items = []

    # ----------------------------- many order items ----------------------------- #
    for item in request.items:

        # Check food
        food = db.query(ProductsModel).filter(
            ProductsModel.id == item.food_id
        ).first()

        if not food:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Food ID {item.food_id} not found"
            )

        if item.quantity <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Quantity must be greater than zero"
            )

        # Calculate subtotal
        subtotal = food.price * item.quantity

        new_order_item = OrderItemsModel(
            order_id=request.order_id,
            food_id=food.id,
            food_name=food.product_name,
            unit_price=food.price,
            quantity=item.quantity,
            subtotal=subtotal
        )

        db.add(new_order_item)
        created_items.append(new_order_item)

    db.commit()

    for item in created_items:
        db.refresh(item)

    return created_items