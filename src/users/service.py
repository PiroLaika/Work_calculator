
from sqlalchemy.ext.asyncio import AsyncSession

from src.users.dao import UsersDAO
from src.users.utils import get_password_hash, verify_password, create_access_token
from src.users.schemas import SUserRegister, SUserAuth, SUserResponse, SLoginResponse
from src.exceptions import (
    AlreadyExistsException, 
    ValidationException, 
    NotFoundException,
    BusinessException
)



class AuthService:
    
    @classmethod
    async def register_user(
        cls,
        session: AsyncSession,
        user_data: SUserRegister
    ) -> SUserResponse:
        """Регистрация пользователя"""        
        # Проверка существования
        existing = await UsersDAO.find_one_or_none(session, login=user_data.login)
        if existing:
            raise AlreadyExistsException(
                message=f"User with login '{user_data.login}' already exists",
                details={"login": user_data.login}
            )
        # Создание пользователя
        user_dict = user_data.model_dump()
        user_dict['password'] = get_password_hash(user_data.password)
        new_user = await UsersDAO.add(session, **user_dict)
        
        return SUserResponse.model_validate(new_user, from_attributes=True)
        
    
    @classmethod
    async def login_user(
        cls,
        session: AsyncSession,
        user_data: SUserAuth
    ) -> SUserResponse:
        """Аутентификация пользователя"""
        user = await UsersDAO.find_one_or_none(session, login=user_data.login)
        
        if not user or not verify_password(user_data.password, user.password):
            raise ValidationException(
                message="Invalid login or password",
                errors={"auth": "Wrong credentials"}
            )
        
        access_token = create_access_token({"sub": str(user.id)})

        return SLoginResponse(
            access_token=access_token,            
            user=SUserResponse.model_validate(user, from_attributes=True),
            from_attributes=True
        )
    
    @classmethod
    async def get_user_by_id(
        cls,
        session: AsyncSession,
        user_id: int
    ) -> SUserResponse:
        """Получить пользователя по ID"""
        user = await UsersDAO.find_one_or_none_by_id(session, user_id)
        if not user:
            raise NotFoundException("User", user_id)
        return SUserResponse.model_validate(user, from_attributes=True)
    
    @classmethod
    async def get_all_users(
        cls,
        session: AsyncSession,
        current_user: UsersDAO.model
    ) -> list[SUserResponse]:
        """Получить всех пользователей (только для админов)"""        
        
        if current_user.role != 'admin':
            raise BusinessException(
                message="Admin access required",
                details={"user_id": current_user.id, "role": current_user.role}
            )
        
        users = await UsersDAO.find_all(session)
        return [SUserResponse.model_validate(u, from_attributes=True) for u in users]