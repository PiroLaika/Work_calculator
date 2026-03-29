from datetime import datetime, timezone, timedelta
from passlib.context import CryptContext
from jose import jwt


from src.config import get_auth_data


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_password_hash(password: str) -> str:
    """Хеширование пароля"""
    print(password)
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверка пароля"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict) -> str:
    """Создание JWT токена"""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(days=30)
    to_encode.update({"exp": expire, "type": "access"})
    auth_data = get_auth_data()
    encode_jwt = jwt.encode(
        to_encode, 
        auth_data['secret_key'], 
        algorithm=auth_data['algorithm']
    )
    return encode_jwt

def create_refresh_token(data: dict) -> str:
    """Создание refresh токена"""
    to_encode = data.copy()   
    expire = datetime.now(timezone.utc) + timedelta(days=30)    
    to_encode.update({"exp": expire, "type": "refresh"})
    auth_data = get_auth_data()
    return jwt.encode(
        to_encode,
        auth_data['secret_key'],
        algorithm=auth_data['algorithm']
    )

def decode_token(token: str) -> dict:
    """Декодирование JWT токена"""
    auth_data = get_auth_data()
    return jwt.decode(
        token, 
        auth_data['secret_key'], 
        algorithms=[auth_data['algorithm']]
    )

