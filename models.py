from __future__ import annotations
from datetime import UTC, datetime
from typing import List, Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, Float, UUID, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column, relationship
from enum import StrEnum
from decimal import Decimal

from database import Base

class UserRole(StrEnum):
    ADMIN = "admin"
    USER = "user"

class Status(StrEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class User(Base):
    __tablename__ = "users"
    id: Mapped[UUID] = mapped_column(UUID(), primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role : Mapped[UserRole] = mapped_column(UserRole(),nullable=False)

class Product(Base):
    __tablename__ = "products"
    id: Mapped[UUID] = mapped_column(UUID(), primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(120), nullable=False)
    price: Mapped[Decimal] = mapped_column(DECIMAL(precision=2), default=0.00 ,nullable=False)
    available_stock : Mapped[int] = mapped_column(Integer, default=0 ,nullable=False)
    sale_start_time : Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False)

class Order(Base):
    __tablename__ = "orders"
    id: Mapped[UUID] = mapped_column(UUID(), primary_key=True, index=True)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)
    product_id: Mapped[UUID] = mapped_column(ForeignKey("products.id"), primary_key=True)
    status: Mapped[Status] = mapped_column(UserRole(), default=Status.PENDING, nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), default_factory=datetime.now(UTC) ,nullable=False)

