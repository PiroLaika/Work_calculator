from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.type_groups.models import TypeGroup
from src.equipment_block.type_groups.schemas import STypeGroupBasicResponse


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