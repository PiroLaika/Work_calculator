import logging
from typing import Any, Dict
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError

from src.exceptions import BusinessException

logger = logging.getLogger(__name__)


def setup_exeption_handlers(app: FastAPI):
    """Обработчиков исключений"""

    @app.exception_handler(BusinessException)
    async def app_exception_handler(request: Request, exc: BusinessException):
        """Обработка кастомных исключений приложения"""
        logger.error(
            f"AppException: {exc.message}",
            extra={
                "details": exc.details,
                "path": request.url.path,
            },
        )

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": {
                    "message": exc.message,
                    "details": exc.details,
                }
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        """Обработка ошибок валидации запросов"""
        errors = []
        for error in exc.errors():
            errors.append(
                {
                    "field": " -> ".join(str(loc) for loc in error["loc"]),
                    "message": error["msg"],
                    "type": error["type"],
                }
            )

        logger.warning(f"Validation error: {errors}", extra={"path": request.url.path})

        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "error": {
                    "message": "Validation failed",
                    "details": {"errors": errors},
                }
            },
        )

    @app.exception_handler(SQLAlchemyError)
    async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
        """Обработка ошибок базы данных"""
        logger.error(
            f"Database error: {str(exc)}",
            extra={"path": request.url.path},
            exc_info=True,
        )

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": {
                    "message": "Database error occurred",
                    "details": {"info": "Internal server error"},
                }
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """Обработка всех остальных исключений"""
        logger.error(
            f"Unexpected error: {str(exc)}",
            extra={"path": request.url.path},
            exc_info=True,
        )

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "error": {
                    "message": "Internal server error",
                    "details": {"info": "Please contact support"},
                }
            },
        )
