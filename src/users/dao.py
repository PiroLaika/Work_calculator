from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from src.dao.base import BaseDAO
from src.users.models import User


class UsersDAO(BaseDAO):
    model = User

    @classmethod
    async def update_refresh_token(
        cls,
        session: AsyncSession,
        user_id: int,
        refresh_token_hash: str,
        expires_at: datetime,
    ) -> None:
        """Обновить refresh токен пользователя"""
        await cls.update_by_id(
            session,
            user_id,
            refresh_token_hash=refresh_token_hash,
            refresh_token_expires_at=expires_at,
        )

    @classmethod
    async def clear_refresh_token(cls, session: AsyncSession, user_id: int) -> None:
        """Очистить refresh токен пользователя"""
        await cls.update_by_id(
            session, user_id, refresh_token_hash=None, refresh_token_expires_at=None
        )
