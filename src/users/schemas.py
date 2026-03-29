import re

from enum import Enum
from pydantic import BaseModel, EmailStr, Field, field_validator

class Roles(str, Enum):
    ADMIN = 'admin'
    USER = 'user'

class SUserRegister(BaseModel):
    login: str = Field(..., min_length=3, max_length=20, description="Логин, от 3 до 20 знаков")
    password: str = Field(..., min_length=5, max_length=50, description="Пароль, от 5 до 50 знаков")
    first_name: str = Field(..., min_length=3, max_length=50, description="Имя, от 3 до 50 символов")
    last_name: str = Field(..., min_length=3, max_length=50, description="Фамилия, от 3 до 50 символов")  
    role: Roles = Field(default=Roles.USER,description="Роль пользователя: user или admin")

class SUserAuth(BaseModel):
    login: str = Field(..., min_length=3, max_length=20, description="Логин, от 3 до 20 знаков")
    password: str = Field(..., min_length=5, max_length=50, description="Пароль, от 5 до 50 знаков")

class SRefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., description="Refresh токен")

class SUserResponse(BaseModel):
    id: int
    login: str = Field(..., min_length=3, max_length=20, description="Логин, от 3 до 20 знаков")
    first_name: str = Field(..., min_length=3, max_length=50, description="Имя, от 3 до 50 символов")
    last_name: str = Field(..., min_length=3, max_length=50, description="Фамилия, от 3 до 50 символов")  
    role: Roles = Field(default=Roles.USER,description="Роль пользователя: user или admin")

class SLoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: SUserResponse

class SRefreshTokenResponse(BaseModel):
    access_token: str

