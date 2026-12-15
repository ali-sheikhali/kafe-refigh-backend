from datetime import datetime
from pydantic import BaseModel, Field


class ProductResponseSchema(BaseModel):
    id: int
    category_id: int
    product_name: str
    product_description: str | None
    price: int
    quantity: int
    is_active: bool
    image_url: str | None
    created_at: datetime
    updated_at: datetime


class NewProductSchema(BaseModel):
    category_id: int = Field(..., gt=0, description="category id")
    product_name: str = Field(..., min_length=2,
                              max_length=150, description="product name")

    product_description: str | None = Field(
    default=None,
    min_length=2,
    max_length=500
)
    price: int = Field(..., ge=0, description="price of product")
    quantity: int = Field(..., ge=0, description="quantity of product")



class NewProductResponseSchema(ProductResponseSchema):
    pass



class EditProductSchema(BaseModel):
    category_id: int | None = Field(default=None, gt=0)

    product_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    product_description: str | None = Field(
        default=None,
        min_length=2,
        max_length=500
    )

    price: int | None = Field(default=None, ge=0)
    quantity: int | None = Field(default=None, ge=0)
    is_active: bool | None = None
