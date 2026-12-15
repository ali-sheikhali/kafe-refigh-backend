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


# ---------------------------------------------------------------------------- #
#                                add new product                               #
# ---------------------------------------------------------------------------- #
@router.post("/", response_model=NewProductResponseSchema)
def create_product(request:NewProductSchema ,db: Session = Depends(get_db), current_user=Depends(get_current_user)):

    category_check = db.query(CategoriesModel).filter(CategoriesModel.id == request.category_id).first()

    if not category_check:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="category not found"
            )  
    new_product = ProductsModel(
        category_id=request.category_id,
        product_name=request.product_name,
        product_description=request.product_description,
        price=request.price,
        quantity=request.quantity,
        is_active=True
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product