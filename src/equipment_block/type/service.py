from sqlalchemy.ext.asyncio import AsyncSession

from src.equipment_block.type.dao import TypeDAO, TypeGroupsDAO
from src.equipment_block.type.schemas import (
    STypeAdd,
    STypePUT,
    STypePATCH,
    STypeBasicResponse,
    STypeGroupAdd,
    STypeGroupBasicResponse,
    STypeGroupFullResponse,
    STypeGroupPUT,
    STypeGroupPATCH,
)
from src.exceptions import NotFoundException, ValidationException, BusinessException


class TypeService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> list[STypeBasicResponse]:
        """Получить базовый список типов"""
        types = await TypeDAO.find_all(session)

        return [
            STypeBasicResponse.model_validate(type, from_attributes=True)
            for type in types
        ]

    @classmethod
    async def get_by_id(cls, session: AsyncSession, type_id: int) -> STypeBasicResponse:
        """Получить тип по ID"""

        # Получаем тип
        type = await TypeDAO.find_one_or_none_by_id(session, type_id)

        # Проверяем, что тип найдена
        if not type:
            raise NotFoundException("Type", type_id)

        return STypeBasicResponse.model_validate(type, from_attributes=True)

    @classmethod
    async def create_type(
        cls, session: AsyncSession, data: STypeAdd
    ) -> STypeBasicResponse:

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.group_id
        )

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

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.group_id
        )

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
    async def _validate_foreign_keys(
        cls, session: AsyncSession, group_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка группы типа
        if group_id:
            group = await TypeGroupsDAO.find_one_or_none_by_id(session, group_id)
            if not group:
                raise NotFoundException("Group", group_id)

    @classmethod
    async def _validate_unique_name(
        cls, session: AsyncSession, name: str | None, exclude_id: int | None = None
    ) -> None:
        """Валидации данных типа"""
        existing_name = None

        if name:
            existing_name = await TypeDAO.find_one_or_none(session, name=name)

        if existing_name and (exclude_id is None or existing_name.id != exclude_id):
            raise ValidationException(
                message=f"Type with name '{name}' already exists",
                errors={"name": "Already exists"},
            )


class TypeGroupService:

    @classmethod
    async def get_basic_list(
        cls, session: AsyncSession
    ) -> list[STypeGroupBasicResponse]:
        """Получить базовый список групп"""
        groups = await TypeGroupsDAO.find_all(session)

        return [
            STypeGroupBasicResponse.model_validate(group, from_attributes=True)
            for group in groups
        ]

    @classmethod
    async def get_by_id(
        cls, session: AsyncSession, group_id: int
    ) -> STypeGroupBasicResponse:
        """Получить группу по ID"""

        # Получаем группу
        group = await TypeGroupsDAO.find_one_or_none_by_id(session, group_id)

        # Проверяем, что группа найдена
        if not group:
            raise NotFoundException("Group", group_id)

        return STypeGroupBasicResponse.model_validate(group, from_attributes=True)

    @classmethod
    async def get_full_list(
        cls,
        session: AsyncSession,
    ) -> list[STypeGroupFullResponse]:
        """Получить список групп c типами"""
        groups = await TypeGroupsDAO.find_full_type_groups(session)

        return [
            STypeGroupFullResponse.model_validate(group, from_attributes=True)
            for group in groups
        ]

    @classmethod
    async def create_group(
        cls, session: AsyncSession, data: STypeGroupAdd
    ) -> STypeGroupBasicResponse:

        # Проверка name
        await cls._validate_unique_name(session, data.name)

        # Создание группы
        new_data = await TypeGroupsDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create group",
                details={"name": data.name},
            )

        return STypeGroupBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_group(
        cls, session: AsyncSession, data: STypeGroupPUT | STypeGroupPATCH
    ) -> STypeGroupBasicResponse:
        """Обновить группу"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования группы
        existing = await TypeGroupsDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Group", data.id)

        # Валидация данных
        await cls._validate_unique_name(session, data.name, exclude_id=data.id)

        # Выполняем обновление
        try:
            updated = await TypeGroupsDAO.update_by_id(
                session, data.id, **update_values
            )

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating group",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating group",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_unique_name(
        cls, session: AsyncSession, name: str | None, exclude_id: int | None = None
    ) -> None:
        """Валидации данных группы"""
        existing_name = None

        if name:
            existing_name = await TypeGroupsDAO.find_one_or_none(session, name=name)

        if existing_name and (exclude_id is None or existing_name.id != exclude_id):
            raise ValidationException(
                message=f"Group with name '{name}' already exists",
                errors={"name": "Already exists"},
            )


class PropertyService:
    pass
