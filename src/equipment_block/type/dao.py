from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession


from src.dao.base import BaseDAO
from src.equipment_block.type.models import Type, TypeGroup, Property, TypeProperty
from src.equipment_block.type.schemas import STypeGroupBasicResponse, STypeGroupFullResponse



class TypeDAO(BaseDAO):
    model = Type


class TypeGroupsDAO(BaseDAO):
    model = TypeGroup
   
    @classmethod
    async def find_full_type_groups(cls, session: AsyncSession) -> list[STypeGroupFullResponse]:
        query = (select(cls.model)
        .options(selectinload(cls.model.types).load_only(TypeDAO.model.id, TypeDAO.model.name, TypeDAO.model.description, TypeDAO.model.group_id))
        )
        result = await session.execute(query)
        result_dao = result.scalars().all()
        result_s = [
            STypeGroupFullResponse.model_validate(row, from_attributes=True)
            for row in result_dao
        ]
        return result_s
    

class PropertysDAO(BaseDAO):
    model = Property




class TypePropertyDAO(BaseDAO):
    model = TypeProperty