from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import async_session_maker

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Получение сессии БД
    """
    async with async_session_maker() as session:
        try:
            yield session
        finally:
            await session.close()