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
    order_items = db.query(OrderItemsModel).filter(
        OrderItemsModel.order_id == order_id).all()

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


# ---------------------------------------------------------------------------- #
#                               edit order items                               #
# ---------------------------------------------------------------------------- #
@router.patch("/{order_item_id}", response_model=OrderItemsResponseSchema)
def update_order_item(
    order_item_id: int,
    request: EditOrderItemCreateSchema,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    order_item = db.query(OrderItemsModel).filter(
        OrderItemsModel.id == order_item_id
    ).first()

    if not order_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found"
        )

    # Check food
    food = db.query(ProductsModel).filter(
        ProductsModel.id == request.food_id
    ).first()

    if not food:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Food ID {request.food_id} not found"
        )

    if request.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Quantity must be greater than zero"
        )

    # Update order item
    order_item.food_id = food.id
    order_item.food_name = food.product_name
    order_item.unit_price = food.price
    order_item.quantity = request.quantity
    order_item.subtotal = food.price * request.quantity

    order = order_item.order


    order.total_price = sum(
    item.subtotal for item in order.items
    )

    db.commit()
    db.refresh(order_item)

    return order_item
