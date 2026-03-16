from sqlalchemy import select
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession

from src.dao.base import BaseDAO
from src.equipment_block.equipment.models import Equipment, Characteristic
from src.equipment_block.type_management.type.dao import TypeDAO



class EquipmentDAO(BaseDAO):
    model = Equipment
 
    @classmethod
    async def find_full_data_by_filter(cls, session: AsyncSession, **filter_by) -> list[Equipment]:        
        query = (
            select(cls.model)
            .options(
                joinedload(cls.model.company),
                joinedload(cls.model.unit),                 
                joinedload(cls.model.characteristic),
                joinedload(cls.model.type).load_only(TypeDAO.model.id, TypeDAO.model.name, TypeDAO.model.description, TypeDAO.model.group_id)
            )
            .filter_by(**filter_by)
        )
        result = await session.execute(query)
        result_dao = result.unique().scalars().all()
        return result_dao

        
class CharacteristicDAO(BaseDAO):
    model = Characteristic
