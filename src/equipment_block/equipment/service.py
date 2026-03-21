from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from src.equipment_block.equipment.schemas import (
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
    SEquipmentAdd,
    SEquipmentWithCharacteristicAdd,
    SCharacteristicAdd,
    SEquipmentPATCH,
    SEquipmentPUT,
    SEquipmentWithCharacteristicUpdate,
)
from src.exceptions import NotFoundException, BusinessException, ValidationException
from src.equipment_block.equipment.dao import EquipmentDAO, CharacteristicDAO
from src.equipment_block.company.dao import CompanyDAO
from src.equipment_block.unit.dao import UnitDAO
from src.equipment_block.type.dao import TypeDAO


class EquipmentService:
    """Сервис для работы с оборудованием"""

    @classmethod
    async def get_basic_list(
        cls, session: AsyncSession, **filters
    ) -> list[SEquipmentBasicResponse]:
        """Получить базовый список оборудования"""
        equipments = await EquipmentDAO.find_all(session, **filters)

        return [
            SEquipmentBasicResponse.model_validate(eq, from_attributes=True)
            for eq in equipments
        ]

    @classmethod
    async def get_full_list(
        cls,
        session: AsyncSession,
    ) -> list[SEquipmentFullResponse]:
        """Получить полную информацию об оборудовании"""
        equipments = await EquipmentDAO.find_full_data_by_filter(session)

        return [
            SEquipmentFullResponse.model_validate(eq, from_attributes=True)
            for eq in equipments
        ]

    @classmethod
    async def get_full_list_by_filter(
        cls, session: AsyncSession, **filter_by
    ) -> list[SEquipmentFullResponse]:
        """Получить полную информацию об оборудовании по фильтру"""
        equipments = await EquipmentDAO.find_full_data_by_filter(session, **filter_by)

        return [
            SEquipmentFullResponse.model_validate(eq, from_attributes=True)
            for eq in equipments
        ]

    @classmethod
    async def get_full_equipment(cls, session, equipment_id):
        """Получаем полных данных оборудования"""
        equipments = await EquipmentDAO.find_full_data_by_filter(
            session, id=equipment_id
        )
        if not equipments:
            raise BusinessException(f"Equipment {equipment_id} not found")
        return SEquipmentFullResponse.model_validate(
            equipments[0], from_attributes=True
        )

    @classmethod
    async def create_equipment(
        cls, session: AsyncSession, data: SEquipmentAdd
    ) -> SEquipmentFullResponse:

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.company_id, data.unit_id, data.type_id
        )

        # Создание оборудования
        try:
            new_equipment = await EquipmentDAO.add(session, **data.model_dump())
            return await cls.get_full_equipment(session, new_equipment.id)
            
        except SQLAlchemyError as e:
            raise BusinessException(
                message=f"Database error while creating equipment",
                details={"operation": "create"},
            )

    @classmethod
    async def create_equipment_with_characteristic(
        cls, session: AsyncSession, data: SEquipmentWithCharacteristicAdd
    ) -> SEquipmentFullResponse:

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.company_id, data.unit_id, data.type_id
        )

        # Разделяем данные на оборудование и характеристику
        equipment_dict, characteristic_dict = cls._split_data(data)

        # Создание оборудования
        try:

            new_equipment = await EquipmentDAO.add(session, **equipment_dict)

            if CharacteristicService._get_characteristic_if_has_data(
                characteristic_dict
            ):
                characteristic_dict["equipment_id"] = new_equipment.id
                await CharacteristicDAO.add(session, **characteristic_dict)

            return await cls.get_full_equipment(session, new_equipment.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while creating equipment",
                details={"operation": "create"},
            )

    @classmethod
    async def update_equipment(
        cls, session: AsyncSession, data: SEquipmentPATCH | SEquipmentPUT
    ) -> SEquipmentFullResponse:
        """Обновить оборудование"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверяем существование оборудования
        existing = await EquipmentDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Equipment", data.id)

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.company_id, data.unit_id, data.type_id
        )

        # Выполняем обновление
        try:
            updated = await EquipmentDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating equipment",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_full_equipment(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating equipment",
                details={"operation": "update"},
            )

    @classmethod
    async def update_equipment_with_characteristic(
        cls, session: AsyncSession, data: SEquipmentWithCharacteristicUpdate
    ) -> SEquipmentFullResponse:
        """Обновить оборудование c характеристиками"""

        # Проверяем существование оборудования
        existing = await EquipmentDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Equipment", data.id)

        # Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.company_id, data.unit_id, data.type_id
        )

        # Разделяем данные на оборудование и характеристику
        equipment_dict, characteristic_dict = cls._split_data(data)

        # Выполняем обновление
        try:
            updated = await EquipmentDAO.update_by_id(
                session, data.id, **equipment_dict
            )

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating equipment",
                    details={"operation": "update"},
                )
            # Возвращаем полные данные
        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating equipment",
                details={"operation": "update"},
            )

        await CharacteristicService._update_characteristic_with_equipment(
            session, data.id, characteristic_dict
        )
        return await cls.get_full_equipment(session, data.id)

    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, company_id: int | None, unit_id: int | None, type_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка компании
        if company_id:
            company = await CompanyDAO.find_one_or_none_by_id(session, company_id)
            if not company:
                raise NotFoundException("Company", company_id)

        # Проверка единиц измерения
        if unit_id:
            unit = await UnitDAO.find_one_or_none_by_id(session, unit_id)
            if not unit:
                raise NotFoundException("Unit", unit_id)

        # Проверка типа
        if type_id:
            type_obj = await TypeDAO.find_one_or_none_by_id(session, type_id)
            if not type_obj:
                raise NotFoundException("Type", type_id)

    @classmethod
    def _split_data(
        cls, data: SEquipmentAdd
    ) -> tuple[dict[str, any], dict[str, any] | None]:
        """
        Разделяет входные данные на словарь оборудования и словарь характеристики
        """
        # Преобразуем Pydantic модель в словарь
        all_data = data.model_dump(exclude_unset=True)

        # Извлекаем характеристики
        characteristic_dict = all_data.pop("characteristic", None)

        # Оставшиеся данные - это оборудование
        equipment_dict = all_data

        return equipment_dict, characteristic_dict


class CharacteristicService:
    """Сервис для работы с характеристиками"""

    @classmethod
    def _get_characteristic_if_has_data(
        cls, characteristic: dict
    ) -> SCharacteristicAdd | None:
        """Проверяет, есть ли в характеристиках хотя бы одно заполненное поле"""

        if not characteristic:
            return {}

        # Проверяем все поля
        for v in characteristic.values():
            if v:
                return characteristic

        return None

    @classmethod
    async def _update_characteristic_with_equipment(
        cls,
        session: AsyncSession,
        equipment_id: int,
        characteristic_data: dict,
    ) -> None:
        """
        Обновить характеристику оборудования (создать/обновить/удалить)
        """
        cleaned_values = {
            k: (None if v == 0 else v) for k, v in characteristic_data.items()
        }

        characteristic_dict = CharacteristicService._get_characteristic_if_has_data(
            cleaned_values
        )

        # Получаем текущую характеристику
        existing_char = await CharacteristicDAO.find_one_or_none(
            session, equipment_id=equipment_id
        )

        # Нет характеристики, но переданы данные - создать
        if not existing_char and characteristic_dict:
            await CharacteristicDAO.add(
                session, equipment_id=equipment_id, **characteristic_dict
            )

        # Есть характеристика и переданы данные - обновить
        elif existing_char and characteristic_dict:

            updated = await CharacteristicDAO.update(
                session, {"equipment_id": equipment_id}, **characteristic_dict
            )
            if updated == 0:
                raise BusinessException(
                    message="Failed to update characteristic",
                    details={"equipment_id": equipment_id},
                )

        # Есть характеристика, но переданы None - удалить
        elif existing_char and characteristic_dict is None:
            deleted = await CharacteristicDAO.delete(session, id=existing_char.id)
            if deleted == 0:
                raise BusinessException(
                    message="Failed to delete characteristic",
                    details={"equipment_id": equipment_id},
                )
