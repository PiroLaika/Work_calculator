from fastapi import APIRouter,Request, Response, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.users.service import AuthService
from src.users.schemas import (
    SUserRegister,
    SUserAuth,
    SUserResponse,
    SLoginResponse,
    SRefreshTokenRequest,
    SRefreshTokenResponse,
)
from src.users.dependencies import get_current_user, get_current_admin_user


from src.users.models import User


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register/",
    status_code=status.HTTP_201_CREATED,
    summary="Регистрация пользователя",
)
async def register_user(
    user_data: SUserRegister, session: AsyncSession = Depends(get_session)
) -> SUserResponse:
    """Регистрация нового пользователя"""
    return await AuthService.register_user(session, user_data)


@router.post("/login/", summary="Вход в систему")
async def login_user(
    response: Response,
    user_data: SUserAuth,
    session: AsyncSession = Depends(get_session),
) -> SLoginResponse:
    """Аутентификация пользователя"""
    result = await AuthService.login_user(session, user_data)

    # Устанавливаем cookie
    response.set_cookie(
        key="access_token",
        value=result.access_token,
        httponly=True,
        max_age=900,  # 15 минут
        samesite="lax",
    )
    response.set_cookie(
        key="refresh_token",
        value=result.refresh_token,
        httponly=True,
        max_age=2592000,  # 30 дней
        samesite="lax",
    )

    return result


@router.post(
    "/logout/", status_code=status.HTTP_204_NO_CONTENT, summary="Выход из системы"
)
async def logout_user(
    response: Response,
    session: AsyncSession = Depends(get_session),
    current_user: User = Depends(get_current_user),
) -> None:
    """Выход пользователя"""
    await AuthService.logout_user(session, current_user.id)
    response.delete_cookie(key="access_token")
    response.delete_cookie(key="refresh_token")
    return None


@router.get("/me/", summary="Информация о текущем пользователе")
async def get_me(current_user: User = Depends(get_current_user)) -> SUserResponse:
    """Получить информацию о текущем пользователе"""
    return SUserResponse.model_validate(current_user, from_attributes=True)


@router.get("/all_users/", summary="Получить всех пользователей")
async def get_all_users(
    current_user: User = Depends(get_current_admin_user),
    session: AsyncSession = Depends(get_session),
) -> list[SUserResponse]:
    """#Получить всех пользователей (только для админов)"""
    users = await AuthService.get_all_users(session, current_user)
    return [SUserResponse.model_validate(u, from_attributes=True) for u in users]


@router.post("/refresh_access_token/", summary="Обновление access токена")
async def refresh_token(
    request: Request, 
    response: Response,
    session: AsyncSession = Depends(get_session)
) -> None:
    """Обновление access токена"""

    refresh_token = request.cookies.get("refresh_token")    
    result = await AuthService.refresh_access_token(session, refresh_token)
    
    response.set_cookie(
        key="access_token",
        value=result.access_token,
        httponly=True,
        max_age=900,  # 15 минут
        samesite="lax",
    )
    return None
