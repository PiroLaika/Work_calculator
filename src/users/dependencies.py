from fastapi import Request, HTTPException, status, Depends
from jose import jwt, JWTError
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.config import get_auth_data
from src.users.utils import decode_token
from src.exceptions import (
    TokenExpiredException,
    UnauthorizedException,
    NotFoundException,
    TokenNoFound,
    ForbiddenException,
    InvalidTokenException
)
from src.users.dao import UsersDAO
from src.users.models import User


async def get_token_from_cookie(request: Request) -> str:
    """Получить access токен из cookie"""
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated"
        )
    return token


async def get_current_user(
    token: str = Depends(get_token_from_cookie),
    session: AsyncSession = Depends(get_session),
):

    payload = decode_token(token)

    # Проверяем тип токена
    print(payload)
    if payload.get("type") != "access":
        raise InvalidTokenException("Invalid token type")

    user_id = payload.get("sub")
    if not user_id:
        raise InvalidTokenException("Invalid token payload")

    user = await UsersDAO.find_one_or_none_by_id(session, int(user_id))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found"
        )

    return user



async def get_current_admin_user(current_user: User = Depends(get_current_user)):
    if current_user.role == "admin":
        return current_user
    raise ForbiddenException(
        message="Admin access required",
        details={
            "user_id": current_user.id,
            "user_login": current_user.login,
            "current_role": current_user.role,
            "required_role": "admin",
        },
    )
