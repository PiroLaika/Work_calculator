from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload, join

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.type_management.group.models import TypeGroup
from src.equipment_block.type_management.type.dao import TypeDAO
from src.equipment_block.type_management.group.schemas import STypeGroupBasicResponse, STypeGroupFullResponse



class TypeGroupsDAO(BaseDAO):
    model = TypeGroup

    @classmethod
    async def find_basic_type_groups(cls) -> list[STypeGroupBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(cls.model.id, cls.model.name, cls.model.description)
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                STypeGroupBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s
    
    @classmethod
    async def find_full_type_groups(cls) -> list[STypeGroupFullResponse]:
        async with async_session_maker() as session:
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
        