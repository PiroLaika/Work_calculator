from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.types.models import Type
from src.equipment_block.types.schemas import STypeFullResponse


class TypesDAO(BaseDAO):
    model = Type

    @classmethod
    async def find_full_data(cls, type_id: int) :#-> STypeFullResponse | None
        async with async_session_maker() as session:
            query = (
                select(cls.model)                
                .options(selectinload(cls.model.properties))
                .options(selectinload(cls.model.equipments))
                .options(selectinload(cls.model.group))
                .filter(cls.model.id == type_id)
            )
            result = await session.execute(query)

            result_dao = result.unique().scalars().all()
            
            if not result_dao:
                return None
            result_s = STypeFullResponse.model_validate(
                result_dao, from_attributes=True
            )
            print(result_dao)
            return result_dao
