from sqlalchemy.ext.asyncio import AsyncSession

from src.equipment_block.equipments.schemas import SEquipmentBasicResponse, SEquipmentFullResponse
from src.equipment_block.equipments.dao import EquipmentDAO


class EquipmentService:
    """Сервис для работы с оборудованием"""
    

    @classmethod
    async def get_basic_list(
        cls, session: AsyncSession,
        **filters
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
        cls,
        session: AsyncSession,
        **filter_by
    ) -> list[SEquipmentFullResponse]:
        """Получить полную информацию об оборудовании по фильтру"""
        equipments = await EquipmentDAO.find_full_data_by_filter(session, **filter_by)
        
        return [
            SEquipmentFullResponse.model_validate(eq, from_attributes=True)
            for eq in equipments
        ]
