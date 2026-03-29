from fastapi import status, HTTPException


class BusinessException(Exception):
    """Базовое бизнес-исключение"""

    def __init__(self, message: str, details: dict[str, any] | None = None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)


class NotFoundException(BusinessException):
    def __init__(self, entity: str, entity_id: any):
        super().__init__(
            message=f"{entity} with id {entity_id} not found",
            details={"entity": entity, "entity_id": entity_id},
        )


class AlreadyExistsException(BusinessException):
    def __init__(self, entity: str, field: str, value: any):
        super().__init__(
            message=f"{entity} with {field}={value} already exists",
            details={"entity": entity, "field": field, "value": value},
        )


class ValidationException(BusinessException):
    def __init__(self, message: str, errors: dict[str, any]):
        super().__init__(message=message, details={"errors": errors})


class InsufficientFundsException(BusinessException):
    def __init__(self, current_balance: float, required_amount: float):
        super().__init__(
            message=f"Insufficient funds: {current_balance} < {required_amount}",
            details={
                "current_balance": current_balance,
                "required_amount": required_amount,
            },
        )


class UnauthorizedException(HTTPException):
    """Ошибка аутентификации (401)"""

    def __init__(self, message: str = "Unauthorized", details: dict | None = None):
        super().__init__(detail={"message": message, "details": details or {}})


class TokenExpiredException(UnauthorizedException):
    """Просроченный токен"""

    def __init__(self, message: str = "Token expired", details: dict | None = None):
        super().__init__(message, details)


class NoJwtException(UnauthorizedException):
    """Ошибка JWT"""

    def __init__(self, message: str = "Invalid JWT token", details: dict | None = None):
        super().__init__(message, details)


class NoUserIdException(UnauthorizedException):
    """Отсутствует user_id в токене"""

    def __init__(
        self, message: str = "User ID not found in token", details: dict | None = None
    ):
        super().__init__(message, details)


class TokenNoFound(HTTPException):
    """Токен не найден в cookie"""

    def __init__(self):
        super().__init__(
            detail={
                "message": "Authentication token not found",
                "details": {"reason": "No token in cookies"},
            }
        )


class ForbiddenException(HTTPException):
    """Доступ запрещен"""

    def __init__(self, message: str = "Access denied", details: dict | None = None):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={"message": message, "details": details or {}},
        )


class AuthException(BusinessException):
    """Базовое исключение для аутентификации"""

    def __init__(
        self,
        message: str = "Authentication error",
        details: dict[str, any] | None = None,
    ):
        super().__init__(message, details)


class InvalidTokenException(AuthException):
    """Исключение: невалидный токен"""

    def __init__(
        self,
        message: str = "Invalid or malformed token",
        details: dict[str, any] | None = None,
    ):
        super().__init__(message=message, details=details)
