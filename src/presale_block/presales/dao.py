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

    @classmethod
    async def find_full_data(cls, presale_id: int):  # -> SPreSaleFullResponse | None:
        async with async_session_maker() as session:
            area_alias = aliased(Area, name="area_alias")

            # Подзапрос для получения всех area_id из cases
            area_ids_query = (
                select(Area.id)  # Выбираем только ID
                .join(Case.areas)  # Соединяем с cases через areas
                .join(cls.model.cases)  # Соединяем с моделью через cases
                .distinct()  # Убираем дубликаты
)
            area_ids_result = await session.execute(area_ids_query)
            area_ids = [row[0] for row in area_ids_result.all()]            


            # Базовый случай - области из подзапроса
            base_query = select(Area).where(Area.id.in_(area_ids))

            # Рекурсивный случай
            recursive_query = select(Area).join(
                area_alias, Area.parent_id == area_alias.id
            )

            # Объединяем в CTE
            cte = base_query.union_all(recursive_query).cte(
                recursive=True, name="area_tree"
            )

            area_tree_alias = aliased(Area, cte)

            query = select(cls.model).options(
                selectinload(cls.model.cases)
                .selectinload(Case.areas)
                .selectinload(area_tree_alias)
                .options(
                    selectinload(area_tree_alias.childrens),
                    # Дополнительные опции загрузки, если нужны
                    selectinload(area_tree_alias.sets)

                )
            )

            result = await session.execute(query)
            areas = result.scalars().all()
            return areas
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
