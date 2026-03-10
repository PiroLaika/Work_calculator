from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from src.equipment_block.equipment.schemas import (
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
    SEquipmentAdd,
)
from src.exceptions import NotFoundException, BusinessException
from src.equipment_block.equipment.dao import EquipmentDAO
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
        equipments = await EquipmentDAO.find_full_data(session)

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
    async def create_equipment(
        cls, session: AsyncSession, data: SEquipmentAdd
    ) -> SEquipmentFullResponse:
        print(data)
        #Бизнес-проверки
        await cls._validate_foreign_keys(
            session, data.company_id, data.unit_id, data.type_id
        )

        # Создание оборудования
        try:
            new_equipment = await EquipmentDAO.add(session, **data.model_dump())
            return new_equipment
        except SQLAlchemyError as e:
            raise BusinessException(
                message=f"Database error while creating equipment",
                details={"operation": "create"},
            )

    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, company_id: int, unit_id: int, type_id: int
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка компании
        company = await CompanyDAO.find_one_or_none_by_id(session, company_id)
        if not company:
            raise NotFoundException("Company", company_id)

        # Проверка единиц измерения
        unit = await UnitDAO.find_one_or_none_by_id(session, unit_id)
        if not unit:
            raise NotFoundException("Unit", unit_id)

        # Проверка типа
        type_obj = await TypeDAO.find_one_or_none_by_id(session, type_id)
        if not type_obj:
            raise NotFoundException("Type", type_id)
