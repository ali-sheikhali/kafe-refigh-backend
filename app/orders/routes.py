from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.orders.models import OrdersModel
from app.orders.schemas import * 
from app.core.security import get_current_user
from app.products.models import ProductsModel
from app.orderItems.models import OrderItemsModel
router = APIRouter(tags=["orders"], prefix="/orders")

# ---------------------------------------------------------------------------- #
#                                all orders list                               #
# ---------------------------------------------------------------------------- #
@router.get("/", response_model=list[OrdersResponseSchema])
def read_orders(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    orders = db.query(OrdersModel).all()

    if not orders:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Orders not found"
        )
    
    return orders


# ---------------------------------------------------------------------------- #
#                                 add new order                                #
# ---------------------------------------------------------------------------- #
@router.post("/", response_model=OrdersCreateResponseSchema)
def create_order(
    request: OrdersCreateSchema,
    db: Session = Depends(get_db)
):
    # 1. Get all requested food IDs
    food_ids = {item.food_id for item in request.items}

    # 2. Fetch products from database
    foods = db.query(ProductsModel).filter(
        ProductsModel.id.in_(food_ids)
    ).all()

    foods_by_id = {food.id: food for food in foods}

    # 3. Check whether all requested foods exist
    missing_ids = food_ids - foods_by_id.keys()

    if missing_ids:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Food IDs not found: {sorted(missing_ids)}"
        )

    # 4. Create order items and calculate total price
    order_items = []
    total_price = 0

    for item in request.items:
        food = foods_by_id[item.food_id]

        subtotal = food.price * item.quantity
        total_price += subtotal

        order_items.append(
            OrderItemsModel(
                food_id=food.id,
                food_name=food.product_name,
                unit_price=food.price,
                quantity=item.quantity,
                subtotal=subtotal
            )
        )

    # 5. Create the order
    new_order = OrdersModel(
        customer_name=request.customer_name,
        customer_phone=request.customer_phone,
        address=request.address,
        total_price=total_price,
        status="confirmed",
        items=order_items
    )

    # 6. Save everything together
    db.add(new_order)

    try:
        db.commit()
        db.refresh(new_order)
    except Exception:
        db.rollback()
        raise

    return new_order

# ---------------------------------------------------------------------------- #
#                                  edit order                                  #
# ---------------------------------------------------------------------------- #
@router.patch("/{order_id}", response_model=OrdersResponseSchema)
def update_order(order_id: int, request: OrdersUpdateSchema, db: Session = Depends(get_db), current_user=Depends(get_current_user)):

    order = db.query(OrdersModel).filter(OrdersModel.id == order_id).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    update_data = request.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(order, key, value)


    db.commit()
    db.refresh(order)

    return order


# ---------------------------------------------------------------------------- #
#                                 delete order                                 #
# ---------------------------------------------------------------------------- #
@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    order = db.query(OrdersModel).filter(OrdersModel.id == order_id).first()

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    db.delete(order)
    db.commit()

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": "Order deleted successfully"}
    )