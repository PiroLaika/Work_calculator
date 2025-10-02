from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.equipments.models import Equipment, Characteristic
from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.equipments.schemas import (
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
)


class EquipmentsDAO(BaseDAO):
    model = Equipment

    @classmethod
    async def find_basic_equipments(cls) -> list[SEquipmentBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(
                    cls.model.id,
                    cls.model.name,
                    cls.model.art,
                    cls.model.popularity,
                    cls.model.company_id,
                    cls.model.type_id,
                    cls.model.unit_id,
                )
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SEquipmentBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s

    @classmethod
    async def find_full_data(cls) -> list[SEquipmentFullResponse]:
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(joinedload(cls.model.company))
                .options(joinedload(cls.model.unit))
                .options(joinedload(cls.model.characteristic))
                .options(joinedload(cls.model.type).load_only(TypesDAO.model.id, TypesDAO.model.name, TypesDAO.model.description, TypesDAO.model.group_id))
                
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()

            if not result_dao:
                return []
            result_s = [
                SEquipmentFullResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s


class CharacteristicsDAO(BaseDAO):
    model = Characteristic
