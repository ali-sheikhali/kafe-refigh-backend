from pydantic import BaseModel, Field, field_validator

class NewCategoriesSchema(BaseModel):
    category_name: str = Field(..., max_length=150, min_length=2, description="Category name")
    