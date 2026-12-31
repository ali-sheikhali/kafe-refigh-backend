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
def read_products(db: Session = Depends(get_db)):
    products = db.query(ProductsModel).order_by(ProductsModel.id.asc()).all()

    if not products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Products not found"
        )
    
    return products


# ---------------------------------------------------------------------------- #
#                            get products by category                          #
# ---------------------------------------------------------------------------- #
@router.get("/category/{category_id}", response_model=list[ProductResponseSchema])
def read_products_by_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(CategoriesModel).filter(
        CategoriesModel.id == category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="category not found"
        )

    products = (
        db.query(ProductsModel)
        .filter(ProductsModel.category_id == category_id)
        .order_by(ProductsModel.id.asc())
        .all()
    )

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


# ---------------------------------------------------------------------------- #
#                                 edit products                                #
# ---------------------------------------------------------------------------- #

@router.patch("/{product_id}", response_model=ProductResponseSchema)
def edit_product(
    product_id: int,
    request: EditProductSchema,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Find product
    product = db.query(ProductsModel).filter(
        ProductsModel.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    # Check category if category_id is provided
    if request.category_id is not None:
        category = db.query(CategoriesModel).filter(
            CategoriesModel.id == request.category_id
        ).first()

        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

    # Update provided fields
    update_data = request.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product


# ---------------------------------------------------------------------------- #
#                                delete product                                #
# ---------------------------------------------------------------------------- #
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    product = db.query(ProductsModel).filter(
        ProductsModel.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    db.delete(product)
    db.commit()

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"message": "Product deleted successfully"}
    )