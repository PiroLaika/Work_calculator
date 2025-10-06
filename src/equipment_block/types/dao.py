from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload, join

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.types.models import Type, TypeGroup, TypeProperty, Property
from src.equipment_block.types.schemas import STypeFullResponse, STypeGroupBasicResponse, STypeGroupFullResponse, SPropertyBasicResponse



class TypesDAO(BaseDAO):
    model = Type

    @classmethod
    async def find_full_data(cls, type_id: int) -> STypeFullResponse | None :
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(selectinload(cls.model.group))             
                .filter(cls.model.id == type_id)
            )
            result = await session.execute(query)
            result_dao = result.scalar_one_or_none()
            
            if not result_dao:
                return None
            result_s = STypeFullResponse.model_validate(
                result_dao, from_attributes=True
            )
            return result_s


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
            .options(selectinload(cls.model.types).load_only(TypesDAO.model.id, TypesDAO.model.name, TypesDAO.model.description, TypesDAO.model.group_id))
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


class TypePropertyDAO(BaseDAO):
    model = TypeProperty