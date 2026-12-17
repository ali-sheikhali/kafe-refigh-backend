from pydantic import BaseModel, ConfigDict


class OrderItemsResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    food_id: int
    food_name: str
    unit_price: int
    quantity: int
    subtotal: int