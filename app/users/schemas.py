from pydantic import BaseModel, Field, field_validator


class UserLoginSchema(BaseModel):
    username: str = Field(... ,max_length=150, description="username")
    password: str = Field(... ,max_length=150, description="password")

class UserCreateSchema(UserLoginSchema):
    pass
