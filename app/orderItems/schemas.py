
from pydantic import BaseModel, Field, ConfigDict


class OrderItemsCreateSchema(BaseModel):
    food_id: int
    quantity: int = Field(..., gt=0)


class OrderItemsResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    food_id: int
    food_name: str
    unit_price: int
    quantity: int
    subtotal: int


class EditOrderItemCreateSchema(BaseModel):
    food_id: int | None = None
    quantity: int | None = Field(None, gt=0)
