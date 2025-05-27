from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.equipments.models import Equipment
from src.equipment_block.equipments.schemas import SEquipmentBasicResponse


class EquipmentsDAO(BaseDAO):
    model = Equipment

    @classmethod
    async def find_basic_equipments(cls) -> list[SEquipmentBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(cls.model.id, cls.model.name, cls.model.art, cls.model.company_id, cls.model.type_id, cls.model.unit_id)
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SEquipmentBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s
    '''   
    @classmethod
    async def find_full_data(cls, presale_id: int) -> SequipmentFullResponse | None:
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(
                    selectinload(cls.model.cases)
                    .selectinload(Case.tag1s)
                    .selectinload(Tag1.tag2s)
                    .selectinload(Tag2.eq_sets)
                )
                .filter(cls.model.id == presale_id)
            )
            result = await session.execute(query)
            result_dao = result.scalar_one_or_none()

            if not result_dao:
                return None
            result_s = SequipmentFullResponse.model_validate(
                result_dao, from_attributes=True
            )
            return result_s
    ''' 
