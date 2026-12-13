from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field
# from alembic.environment import Optional


class UserBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=1, max_length=100)
    # password: str = Field(min_length=1, max_length=100)


class UserCreate(UserBase):
    password: str = Field(min_length=8)
    

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)
    id_user: int
    creation_date: datetime

class UserUpdate(BaseModel):
    email: EmailStr | None = Field(default=None, max_length=120)


class Token(BaseModel):
    access_token: str
    token_type: str