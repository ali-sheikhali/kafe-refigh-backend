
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


class ProductsModel(Base):
    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint("price >= 0", name="check_product_price"),
        CheckConstraint("quantity >= 0", name="check_product_quantity"),
    )

    id = Column(Integer, primary_key=True, index=True)

    category_id = Column(
        Integer,
        ForeignKey("categories.id", ondelete="RESTRICT"),
        nullable=False,
    )

    product_name = Column(String(150), nullable=False)
    product_description = Column(Text, nullable=True)

    price = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False, default=0)

    is_active = Column(Boolean, nullable=False, default=True)

    image_url = Column(String(500), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    category = relationship("CategoriesModel", back_populates="products")
