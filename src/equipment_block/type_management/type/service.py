from sqlalchemy.ext.asyncio import AsyncSession

from src.equipment_block.type_management.type.dao import TypeDAO
from src.equipment_block.type_management.type.schemas import (
    STypeAdd,
    STypePUT,
    STypePATCH,
    STypeBasicResponse,
)
from src.exceptions import NotFoundException, ValidationException, BusinessException


class TypeService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[STypeBasicResponse]:
        """Получить базовый список компаний"""
        types = await TypeDAO.find_all(session)

        return [
            STypeBasicResponse.model_validate(type, from_attributes=True)
            for type in types
        ]

    @classmethod
    async def get_by_id(
        cls, session: AsyncSession, type_id: int
    ) -> STypeBasicResponse:
        """Получить тип по ID"""

        # Получаем тип
        type = await TypeDAO.find_one_or_none_by_id(session, type_id)

        # Проверяем, что тип найдена
        if not type:
            raise NotFoundException("Company", type_id)

        return STypeBasicResponse.model_validate(type, from_attributes=True)

    @classmethod
    async def create_type(
        cls, session: AsyncSession, data: STypeAdd
    ) -> STypeBasicResponse:

        # Проверка name
        await cls._validate_unique_name(session, data.name)

        # Создание типа оборудования
        new_data = await TypeDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create type",
                details={"name": data.name},
            )

        return STypeBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_type(
        cls, session: AsyncSession, data: STypePUT | STypePATCH
    ) -> STypeBasicResponse:
        """Обновить тип"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования типа
        existing = await TypeDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Type", data.id)

        # Валидация данных
        await cls._validate_unique_name(session, data.name, exclude_id=data.id)

        # Выполняем обновление
        try:
            updated = await TypeDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating type",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating type",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_unique_name(
        cls, session: AsyncSession, name: str | None, exclude_id : int | None = None
    ) -> None:
        """Валидации данных типа"""
        existing_name = None
        
        if name:
            existing_name = await TypeDAO.find_one_or_none(
                session, name=name
            )

        if existing_name and (exclude_id is None or existing_name.id != exclude_id):
            raise ValidationException(
                message=f"Type with name '{name}' already exists",
                errors={"name": "Already exists"},
            )

