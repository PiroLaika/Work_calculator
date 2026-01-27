class BusinessException(Exception):
    """Базовое бизнес-исключение"""
    def __init__(
        self,
        message: str,
        details: dict[str, any] | None = None
    ):
        self.message = message  
        self.details = details or {}
        super().__init__(self.message)



class NotFoundException(BusinessException):
    def __init__(self, entity: str, entity_id: any):
        super().__init__(
            message=f"{entity} with id {entity_id} not found",
            details={"entity": entity, "entity_id": entity_id}
        )


class AlreadyExistsException(BusinessException):
    def __init__(self, entity: str, field: str, value: any):
        super().__init__(
            message=f"{entity} with {field}={value} already exists",
            details={"entity": entity, "field": field, "value": value}
        )


class ValidationException(BusinessException):
    def __init__(self, message: str, errors: dict[str, any]):
        super().__init__(
            message=message,
            details={"errors": errors}
        )


class InsufficientFundsException(BusinessException):
    def __init__(self, current_balance: float, required_amount: float):
        super().__init__(
            message=f"Insufficient funds: {current_balance} < {required_amount}",
            details={
                "current_balance": current_balance,
                "required_amount": required_amount
            }
        )