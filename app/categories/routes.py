from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from app.core.database import get_db
from app.categories.models import CategoriesModel
from app.core.security import get_current_user
from app.categories.schemas import *

router = APIRouter(tags=["categories"], prefix="/categories")


# ---------------------------------------------------------------------------- #
#                              show all categories                             #
# ---------------------------------------------------------------------------- #
@router.get("/")
def read_categories(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    categories = db.query(CategoriesModel).all()

    if categories is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categories not found")
    return categories


# ---------------------------------------------------------------------------- #
#                               add new category                               #
# ---------------------------------------------------------------------------- #
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_category(request: NewCategoriesSchema, db: Session = Depends(get_db), current_user=Depends(get_current_user)):

    existing_category = db.query(CategoriesModel).filter(
        CategoriesModel.category_name == request.category_name
    ).first()


    if existing_category:
        raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail="Category already exists"
    )
    new_category = CategoriesModel(category_name=request.category_name)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

# ---------------------------------------------------------------------------- #
#                                delete category                               #
# ---------------------------------------------------------------------------- #

@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    category = db.query(CategoriesModel).filter(CategoriesModel.id == category_id).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "category not found"
        )

    db.delete(category)
    db.commit()

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "message": "Category deleted successfully"
        }
    )

# ---------------------------------------------------------------------------- #
#                            edit name of category                            #
# ---------------------------------------------------------------------------- #
@router.put("/{category_id}", response_model=CategoryResponseSchema)
def edit_category(request:EditCategorySchema, category_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    category = db.query(CategoriesModel).filter(CategoriesModel.id == category_id).first()
    
    if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail= "category not found"
            )
    category.category_name = request.category_name

    db.commit()
    db.refresh(category)

    return category    
    
