from sqlalchemy import Column, Integer, String
from app.core.database import Base


class CategoriesModel(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    category_name = Column(String(150), nullable=False)