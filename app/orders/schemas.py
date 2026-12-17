from datetime import datetime
from pydantic import BaseModel, Field


class OrdersResponseSchema(BaseModel):
    id: int = Field(...)
    customer_name: str = Field(..., description="Name of the customer")
    customer_phone: str = Field(..., description="Phone number of the customer")
    address: str = Field(..., description="Address of the customer")
    total_price: float = Field(..., description="Total price of the order")
    status: str = Field(..., description="Status of the order")
    created_at: datetime = Field(..., description="Timestamp when the order was created")
    updated_at: datetime | None = Field(
    default=None,
    description="Timestamp when the order was last updated"
    )
class OrdersCreateResponseSchema(OrdersResponseSchema):
    pass

class OrdersCreateSchema(BaseModel):
    customer_name: str = Field(..., description="Name of the customer")
    customer_phone: str = Field(..., description="Phone number of the customer")
    address: str = Field(..., description="Address of the customer")
    total_price: float = Field(..., description="Total price of the order")


class OrdersUpdateSchema(BaseModel):
    customer_name: str | None = None
    customer_phone: str | None = None
    address: str | None = None
    total_price: float | None = None
    status: str | None = None