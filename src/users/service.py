from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession

from src.users.dao import UsersDAO
from src.users.utils import (
    get_password_hash,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)
from src.users.schemas import (
    SUserRegister,
    SUserAuth,
    SUserResponse,
    SLoginResponse,
    SRefreshTokenResponse,
)
from src.exceptions import (
    AlreadyExistsException,
    ValidationException,
    NotFoundException,
    BusinessException,
    InvalidTokenException,
    TokenExpiredException,
)


class AuthService:

    @classmethod
    async def register_user(
        cls, session: AsyncSession, user_data: SUserRegister
    ) -> SUserResponse:
        """Регистрация пользователя"""
        # Проверка существования
        existing = await UsersDAO.find_one_or_none(session, login=user_data.login)
        if existing:
            raise AlreadyExistsException(
                message=f"User with login '{user_data.login}' already exists",
                details={"login": user_data.login},
            )
        # Создание пользователя
        user_dict = user_data.model_dump()
        del user_dict["password"]
        user_dict["password_hash"] = get_password_hash(user_data.password)
        new_user = await UsersDAO.add(session, **user_dict)

        return SUserResponse.model_validate(new_user, from_attributes=True)

    @classmethod
    async def login_user(
        cls, session: AsyncSession, user_data: SUserAuth
    ) -> SUserResponse:
        """Аутентификация пользователя"""
        user = await UsersDAO.find_one_or_none(session, login=user_data.login)

        if not user or not verify_password(user_data.password, user.password_hash):
            raise ValidationException(
                message="Invalid login or password",
                errors={"auth": "Wrong credentials"},
            )

        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})

        # Сохраняем hash refresh токен в БД
        refresh_expires_at = datetime.now(timezone.utc) + timedelta(days=30)
        refresh_expires_at_naive = refresh_expires_at.replace(tzinfo=None)
        refresh_token_hash = get_password_hash(refresh_token)

        await UsersDAO.update_refresh_token(
            session, user.id, refresh_token_hash, refresh_expires_at_naive
        )

        return SLoginResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            user=SUserResponse.model_validate(user, from_attributes=True),
            from_attributes=True,
        )

    @classmethod
    async def get_user_by_id(cls, session: AsyncSession, user_id: int) -> SUserResponse:
        """Получить пользователя по ID"""
        user = await UsersDAO.find_one_or_none_by_id(session, user_id)
        if not user:
            raise NotFoundException("User", user_id)
        return SUserResponse.model_validate(user, from_attributes=True)

    @classmethod
    async def get_all_users(
        cls, session: AsyncSession, current_user: UsersDAO.model
    ) -> list[SUserResponse]:
        """Получить всех пользователей (только для админов)"""

        if current_user.role != "admin":
            raise BusinessException(
                message="Admin access required",
                details={"user_id": current_user.id, "role": current_user.role},
            )

        users = await UsersDAO.find_all(session)
        return [SUserResponse.model_validate(u, from_attributes=True) for u in users]

    @classmethod
    async def refresh_access_token(
        cls, session: AsyncSession, refresh_token: str
    ) -> SRefreshTokenResponse:
        """Обновление access токена по refresh токену"""

        # Декодируем refresh токен
        payload = decode_token(refresh_token)

        # Проверяем тип токена
        if payload.get("type") != "refresh":
            raise InvalidTokenException("Invalid token type")

        raw_user_id = payload.get("sub")
        if not raw_user_id:
            raise InvalidTokenException("Invalid token payload")

        try:
            user_id = int(raw_user_id)
        except (ValueError, TypeError):
            raise InvalidTokenException("Invalid user ID format")

        # Проверяем наличие пользователя в БД
        user = await UsersDAO.find_one_or_none_by_id(session, user_id)
        if not user:
            raise NotFoundException("User not found")

        # Проверяем наличие refresh токена в БД
        if not user.refresh_token_hash or not verify_password(
            refresh_token, user.refresh_token_hash
        ):
            raise InvalidTokenException("Refresh token not found")

        # Проверяем срок действия
        now_naive = datetime.now(timezone.utc).replace(tzinfo=None)
        if (
            not user.refresh_token_expires_at
            or user.refresh_token_expires_at < now_naive
        ):
            raise TokenExpiredException("Refresh token expired")

        # Создаем новые токены
        new_access_token = create_access_token({"sub": str(user.id)})

        return SRefreshTokenResponse(access_token=new_access_token)

    @classmethod
    async def logout_user(cls, session: AsyncSession, user_id: int) -> None:
        """Выход пользователя - удаляем refresh токен"""
        await UsersDAO.clear_refresh_token(session, user_id)
        return None
