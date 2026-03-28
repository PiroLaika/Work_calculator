from fastapi import Request, HTTPException, status, Depends
from jose import jwt, JWTError
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.config import get_auth_data
from src.exceptions import TokenExpiredException, UnauthorizedException, NotFoundException, TokenNoFound, ForbiddenException
from src.users.dao import UsersDAO
from src.users.models import User


def get_token(request: Request):
    token = request.cookies.get('users_access_token')
    if not token:
        raise TokenNoFound()
    return token


async def get_current_user(
    token: str = Depends(get_token),
    session: AsyncSession = Depends(get_session)  
):
    try:
        auth_data = get_auth_data()
        payload = jwt.decode(token, auth_data['secret_key'], algorithms=auth_data['algorithm'])
    except JWTError as e:        
        raise UnauthorizedException(
            message="Invalid token",
            details={"error": str(e)}
        )

    expire: str = payload.get('exp')
    if not expire:
        raise TokenExpiredException(
            message="Token has no expiration",
            details={"token": token[:10] + "..."}
        )
    
    expire_time = datetime.fromtimestamp(int(expire), tz=timezone.utc)
    if expire_time < datetime.now(timezone.utc):
        raise TokenExpiredException(
            message="Token has expired",
            details={"expired_at": expire_time.isoformat()}
        )

    user_id: str = payload.get('sub')
    if not user_id:
        raise UnauthorizedException(
            message="Invalid token payload",
            details={"missing": "sub"}
        )

    # Передаем session в DAO
    user = await UsersDAO.find_one_or_none_by_id(session, int(user_id))
    
    if not user:
        raise NotFoundException(
            message="User not found",
            details={"user_id": user_id}
        )
    return user


async def get_current_admin_user(current_user: User = Depends(get_current_user)):
    if current_user.role == 'admin':
        return current_user
    raise ForbiddenException(
        message="Admin access required",
        details={
            "user_id": current_user.id,
            "user_login": current_user.login,
            "current_role": current_user.role,
            "required_role": "admin"
        }
    )