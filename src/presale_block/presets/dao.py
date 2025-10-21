from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.presets.models import Preset, PresetEquipment
from src.presale_block.presets.schemas import (
    SPreSetBasicResponse,
)


class PreSetsDAO(BaseDAO):
    model = Preset

    @classmethod
    async def find_basic_presets(cls) -> list[SPreSetBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(cls.model.id, cls.model.name, cls.model.description)
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SPreSetBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s


class PresetEquipmentDAO(BaseDAO):
    model = PresetEquipment