from sqlalchemy.ext.asyncio import AsyncSession

from src.equipment_block.unit.dao import UnitDAO
from src.equipment_block.unit.schemas import (
    SUnitAdd,
    SUnitPUT,
    SUnitPATCH,
    SUnitBasicResponse,
)
from src.exceptions import NotFoundException, ValidationException, BusinessException


class UnitService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[SUnitBasicResponse]:
        """Получить базовый список ед. изм."""
        units = await UnitDAO.find_all(session)

        return [
            SUnitBasicResponse.model_validate(unit, from_attributes=True)
            for unit in units
        ]

    @classmethod
    async def get_by_id(
        cls, session: AsyncSession, unit_id: int
    ) -> SUnitBasicResponse:
        """Получить ед. изм. по ID"""

        # Получаем ед. изм.

        company = await UnitDAO.find_one_or_none_by_id(session, unit_id)

        # Проверяем, что ед. изм. найдены
        if not company:
            raise NotFoundException("Unit", unit_id)

        return SUnitBasicResponse.model_validate(company, from_attributes=True)

    @classmethod
    async def create_unit(
        cls, session: AsyncSession, data: SUnitAdd
    ) -> SUnitBasicResponse:

        # Проверка short_name и full_name
        await cls._validate_unique_names(session, data.short_name, data.full_name)

        # Создание ед. изм.
        new_company = await UnitDAO.add(session, **data.model_dump())

        if not new_company:
            raise BusinessException(
                message="Failed to create unit",
                details={"short_name": data.short_name},
            )

        return SUnitBasicResponse.model_validate(new_company, from_attributes=True)

    @classmethod
    async def update_unit(
        cls, session: AsyncSession, data: SUnitPUT | SUnitPATCH
    ) -> SUnitBasicResponse:
        """Обновить ед. изм."""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования
        existing = await UnitDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Unit", data.id)

        # Валидация данных
        await cls._validate_unique_names(session, data.short_name, data.full_name, exclude_id=data.id)

        # Выполняем обновление
        try:
            updated = await UnitDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating unit",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating unit",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_unique_names(
        cls, session: AsyncSession, short_name: str | None, full_name: str | None, exclude_id : int | None = None
    ) -> None:
        """Валидации данных ед. изм."""
        existing_short_name = None
        existing_full_name = None

        if short_name:
            existing_short_name = await UnitDAO.find_one_or_none(
                session, short_name=short_name
            )

        if existing_short_name and (exclude_id is None or existing_short_name.id != exclude_id):
            raise ValidationException(
                message=f"Unit with short name '{short_name}' already exists",
                errors={"short_name": "Already exists"},
            )

        if full_name:
            existing_full_name = await UnitDAO.find_one_or_none(
                session, full_name=full_name
            )

        if existing_full_name and (exclude_id is None or existing_short_name.id != exclude_id):
            raise ValidationException(
                message=f"Unit with full name '{full_name}' already exists",
                errors={"full_name": "Already exists"},
            )
