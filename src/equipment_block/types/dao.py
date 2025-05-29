from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload, join

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.types.models import Type
from src.equipment_block.types.schemas import STypeFullResponse
from src.equipment_block.type_propertys.models import TypeProperty
from src.equipment_block.propertys.models import Property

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
                .options(join(cls.model, TypeProperty,cls.model.id == TypeProperty.type_id))                
                .filter(cls.model.id == type_id)
            )
            result = await session.execute(query)
            result_dao = result.scalar_one_or_none()
            
            # if not result_dao:
            #     return None
            # result_s = STypeFullResponse.model_validate(
            #     result_dao, from_attributes=True
            # )
            # return result_s

            return result_dao