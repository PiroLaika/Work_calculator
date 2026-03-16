from sqlalchemy import select
from sqlalchemy.orm import load_only

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.type_management.property.models import Property
from src.equipment_block.type_management.property.schemas import  SPropertyBasicResponse


        
class PropertysDAO(BaseDAO):
    model = Property

    @classmethod
    async def find_basic_propertys(cls) -> list[SPropertyBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(cls.model.id, cls.model.name, cls.model.description)
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SPropertyBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s

