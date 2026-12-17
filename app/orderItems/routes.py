from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.orderItems.models import OrderItemsModel
from app.orderItems.schemas import * 
from app.core.security import get_current_user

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