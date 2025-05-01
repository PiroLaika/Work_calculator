import re

from enum import Enum
from pydantic import BaseModel, EmailStr, Field, field_validator

class Roles(str, Enum):
    ADMIN = 'admin'
    USER = 'user'

class SUserRegister(BaseModel):
    username: str = Field(..., description="Имя пользователя")
    password: str = Field(..., min_length=5, max_length=50, description="Пароль, от 5 до 50 знаков")
    first_name: str = Field(..., min_length=3, max_length=50, description="Имя, от 3 до 50 символов")
    last_name: str = Field(..., min_length=3, max_length=50, description="Фамилия, от 3 до 50 символов")  
    role: Roles = Field(default=Roles.USER,description="Роль пользователя: user или admin")

class SUserAuth(BaseModel):
    username: str = Field(..., description="Имя пользователя")
    password: str = Field(..., min_length=5, max_length=50, description="Пароль, от 5 до 50 знаков")