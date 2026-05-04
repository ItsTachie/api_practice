from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from decimal import Decimal
from models import UserRole, Status
from uuid import UUID

class UserBase(BaseModel):
    username: str
    email: EmailStr 

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id : UUID
    role : UserRole
    model_config = ConfigDict(from_attributes=True)

class ProductBase(BaseModel):
    name: str
    description : str
    price : Decimal
    available_stock : int
    sale_start_time: datetime

class ProductCreate(ProductBase):
    pass

class ProductRead(ProductBase):
    id : UUID
    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    product_id: UUID

class OrderRead(BaseModel):
    id : UUID
    user_id : UUID
    product_id :UUID
    status: Status
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
