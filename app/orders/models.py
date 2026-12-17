from sqlalchemy import (
    Integer,
    String,
    Column,
    Text,
    Boolean,
    ForeignKey,
    DateTime,
    func,
    CheckConstraint,
)
from sqlalchemy.orm import relationship
from app.core.database import Base


class OrdersModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    customer_phone = Column(String(11), nullable=False)
    address = Column(Text, nullable=False)
    total_price = Column(Integer, nullable=False)
    status = Column(
        String(50),
        default="confirmed",
        nullable=False,
        info={"allowed_values": ["confirmed", "cancelled"]},
    )
    __table_args__ = (
        CheckConstraint("status IN ('confirmed', 'cancelled')",
                        name="ck_orders_status"),
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    items = relationship(
        "OrderItemsModel",
        back_populates="order",
        cascade="all, delete-orphan"
    )
