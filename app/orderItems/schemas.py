from pydantic import BaseModel, ConfigDict, Field


class OrderItemsResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    food_id: int
    food_name: str
    unit_price: int
    quantity: int
    subtotal: int


class OrderItemCreateSchema(BaseModel):
    food_id: int
    quantity: int = Field(..., gt=0, description="quantity of order")


class OrderItemsCreateSchema(BaseModel):
    order_id: int
    items: list[OrderItemCreateSchema]


class EditOrderItemCreateSchema(BaseModel):
    food_id: int | None = None
    quantity: int | None = Field(None, gt=0, description="quantity of order")    