from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker,AsyncSession
from sqlalchemy.orm import DeclarativeBase

sqlite_url = "sqlite+aiosqlite:///database.db"

engine = create_async_engine(
    sqlite_url, 
    connect_args={"check_same_thread": False}
)

# async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

