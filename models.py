from sqlmodel import Field, SQLModel
from datetime import datetime, timezone
from decimal import Decimal

from enum import Enum
import uuid

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"

class Status(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"

class Product(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(index=True)
    description: str
    price: Decimal = Field(default=0, decimal_places=2)
    available_stock : int
    sale_start_time : datetime

class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    username: str = Field(unique=True)
    email: str = Field(unique=True)
    hashed_password: str 
    role : UserRole = Field(default=UserRole.USER)

class Order(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id : uuid.UUID = Field(foreign_key="user.id")
    product_id : uuid.UUID  = Field(foreign_key="product.id")
    status : Status = Field(default=Status.PENDING)
    created_at : datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

