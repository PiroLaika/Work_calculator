from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, aliased

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.presales.models import PreSale
from src.presale_block.presales.schemas import (
    SPreSaleBasicResponse,
    SPreSaleFullResponse,
)
from src.presale_block.cases.models import Case
from src.presale_block.areas.models import Area
from src.presale_block.sets.models import Set
from src.presale_block.sets.models import SetEquipment
from src.equipment_block.equipments.models import Equipment
from src.equipment_block.types.models import Type


class PreSalesDAO(BaseDAO):
    model = PreSale

    @classmethod
    async def find_basic_presales(cls) -> list[SPreSaleBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(
                    cls.model.id,
                    cls.model.preset_id,
                    cls.model.name,
                    cls.model.description,
                )
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SPreSaleBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s


    # @classmethod
    # async def find_full_data(cls, presale_id: int):  # -> SPreSaleFullResponse | None:
    #     async with async_session_maker() as session:
    #         query = (
    #             select(cls.model)
    #             .options(
    #                 selectinload(cls.model.cases)
    #                 .selectinload(Case.sets)
    #                 .selectinload(Set.set_equipments)
    #                 .joinedload(SetEquipment.equipment)
    #                 .load_only(Equipment.id, Equipment.art, Equipment.name)
    #                 .joinedload(Equipment.company)
    #             )
    #             .options(
    #                 selectinload(cls.model.cases)
    #                 .selectinload(Case.areas)
    #                 .selectinload(Area.sets)
    #                 .selectinload(Set.set_equipments)
    #                 .joinedload(SetEquipment.equipment)
    #                 .load_only(Equipment.id, Equipment.art, Equipment.name)
    #                 .joinedload(Equipment.company)
    #             )
    #             .options(
    #                 selectinload(cls.model.cases)
    #                 .selectinload(Case.areas)
    #                 .selectinload(Area.sets)
    #                 .selectinload(Set.set_equipments)
    #                 .joinedload(SetEquipment.equipment)
    #                 .load_only(Equipment.id, Equipment.art, Equipment.name)
    #                 .joinedload(Equipment.unit)
    #             )
    #             .options(
    #                 selectinload(cls.model.cases)
    #                 .selectinload(Case.areas)
    #                 .selectinload(Area.sets)
    #                 .selectinload(Set.set_equipments)
    #                 .joinedload(SetEquipment.equipment)
    #                 .load_only(Equipment.id, Equipment.art, Equipment.name)
    #                 .joinedload(Equipment.characteristic)
    #             )
    #             .options(
    #                 selectinload(cls.model.cases)
    #                 .selectinload(Case.areas)
    #                 .selectinload(Area.sets)
    #                 .selectinload(Set.set_equipments)
    #                 .joinedload(SetEquipment.equipment)
    #                 .load_only(Equipment.id, Equipment.art, Equipment.name)
    #                 .joinedload(Equipment.type)
    #                 .load_only(Type.id, Type.description, Type.name)
    #             )
    #             .filter(cls.model.id == presale_id)
    #         )

    #         result = await session.execute(query)
    #         result_dao = result.scalar_one_or_none()
    #         return result_dao
    #         if not result_dao:
    #             return None
    #         result_s = SPreSaleFullResponse.model_validate(
    #             result_dao, from_attributes=True
    #         )
    #         return result_s
