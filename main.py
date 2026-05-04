from fastapi import FastAPI, Depends
from typing import Annotated
from uuid import UUID
from database import get_session, create_db_and_tables
from contextlib import asynccontextmanager
from sqlmodel.ext.asyncio.session import AsyncSession
import models

@asynccontextmanager
async def lifespan(_app: FastAPI):
    await create_db_and_tables()   
    yield

app = FastAPI(lifespan=lifespan)

SessionDep = Annotated[AsyncSession, Depends(get_session)]


@app.post("/api/v1/auth/register")
def register_user():
    return {"message": "hello world"}

@app.post("/api/v1/auth/token")
def authenticate_user():
    return {"message": "hello world"}

@app.post("/api/v1/admin/products")
def create_new_product():
    return {"message": "hello world"}

@app.get("/api/v1/products")
def get_products():
    return {"message": "hello world"}

@app.get("/api/v1/products/{id}")
def get_product_by_id(id: UUID):
    return {"message": "hello world"}

@app.post("/api/v1/checkout/{product_id}")
def purchase_item(product_id: UUID):
    return {"message": "hello world"}


'''
WS	
/ws/inventory/{product_id}	
WebSocket connection for live stock updates.	
Public
'''

