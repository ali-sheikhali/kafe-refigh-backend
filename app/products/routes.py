from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.categories.models import CategoriesModel
from app.core.security import get_current_user
from app.products.models import ProductsModel
from app.products.schemas import *


router = APIRouter(tags=["products"], prefix="/products")

# ---------------------------------------------------------------------------- #
#                               get all products                               #
# ---------------------------------------------------------------------------- #
@router.get("/", response_model=list[ProductResponseSchema])
def read_products(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    products = db.query(ProductsModel).all()

    if not products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Products not found"
        )
    
    return products