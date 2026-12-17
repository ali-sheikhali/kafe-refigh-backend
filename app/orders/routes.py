from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.orders.models import OrdersModel
from app.orders.schemas import * 
from app.core.security import get_current_user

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
def create_order(request: OrdersCreateSchema, db: Session = Depends(get_db)):
    new_order = OrdersModel(
        customer_name=request.customer_name,
        customer_phone=request.customer_phone,
        address=request.address,
        total_price=request.total_price,
        status="confirmed"
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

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