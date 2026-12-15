from datetime import datetime
from pydantic import BaseModel, Field


class ProductResponseSchema(BaseModel):
    id: int
    category_id: int
    product_name: str
    product_description: str
    price: int
    quantity: int
    is_active: bool
    image_url: str
    created_at: datetime
    created_at: datetime