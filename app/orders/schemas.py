
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.orderItems.schemas import (
    OrderItemsCreateSchema,
    OrderItemsResponseSchema,
)


class OrdersCreateSchema(BaseModel):
    customer_name: str = Field(..., max_length=100)
    customer_phone: str = Field(
        ...,
        min_length=11,
        max_length=11,
        pattern=r"^09\d{9}$"
    )
    address: str
    items: list[OrderItemsCreateSchema] = Field(..., min_length=1)


class OrdersResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_name: str
    customer_phone: str
    address: str
    total_price: int
    status: Literal["confirmed", "cancelled"]
    created_at: datetime
    updated_at: datetime | None = None
    items: list[OrderItemsResponseSchema]


class OrdersCreateResponseSchema(OrdersResponseSchema):
    pass


class OrdersUpdateSchema(BaseModel):
    status: Literal["confirmed", "cancelled"] | None = None
