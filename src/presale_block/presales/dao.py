from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload
from sqlalchemy.ext.asyncio import AsyncSession

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.presales.models import PreSale
from src.presale_block.presales.schemas import SPreSaleBasicResponse, SPreSaleFullResponse, SPreSaleWithRootAreaResponse, SPreSaleWithCaseSetAndRootAreaResponse
from src.presale_block.areas.schemas import SAreaReturn

from src.presale_block.cases.dao import CasesDAO
from src.presale_block.areas.dao import AreasDAO
from src.presale_block.sets.dao import SetDAO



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
    async def find_full_data(cls, presale_id: int) -> SPreSaleFullResponse | None:
        async with async_session_maker() as session:            
            # получаем presale с root зоной
            presale_with_root_area = await PreSalesDAO._get_presale_with_root_area(session, presale_id)            

            if not presale_with_root_area:
                return None

            # Собираем ID всех root areas
            root_areas_ids = [
                area.id for case in presale_with_root_area.cases for area in case.areas
            ]

            # Получаем всех потомков areas через path
            all_descendants = await AreasDAO._get_all_descendants_by_path(
                session, root_areas_ids
            )
            
            # Включаем также root areas в общий список
            all_areas = []
            for case in presale_with_root_area.cases:                
                all_areas.extend(case.areas)
            all_areas.extend(all_descendants)

            # Собираем ID всех case
            case_ids = [
                case.id for case in presale_with_root_area.cases
            ]

            # Собираем ID всех areas
            area_ids = [
                area.id for area in all_areas
            ]

            # Получаем всех set, которые относятся к areas и cases
            all_sets = await SetDAO._get_all_set_by_area_ids_and_case_ids(
                session, area_ids, case_ids
            )
           
            # Добавлем set в area
            areas_with_sets = AreasDAO._insert_sets_in_areas(all_areas, all_sets)

            # Добавлем set в case
            presale_with_case_set_and_root_area = CasesDAO._insert_sets_in_cases(presale_with_root_area, all_sets)

            # Строим дерево
            area_tree = AreasDAO._build_tree(areas_with_sets)

            result_presale = PreSalesDAO._insert_area_tree_in_root_area(presale_with_case_set_and_root_area, area_tree)

            return result_presale

    @classmethod
    async def _get_presale_with_root_area(cls, session, presale_id: int) -> SPreSaleWithRootAreaResponse | None: 
        query = (
            select(cls.model)
            .options(selectinload(cls.model.cases).selectinload(CasesDAO.model.areas))
            .filter(cls.model.id == presale_id)
        )

        result = await session.execute(query)
        result_presale =  result.scalar_one_or_none()
    
        if not result_presale:
            return None
        #Приобразуем Presale в Pydantic модель
        result_presale_model = SPreSaleWithRootAreaResponse.model_validate(
            result_presale, from_attributes=True
        )
        return result_presale_model

    @classmethod
    def _insert_area_tree_in_root_area(cls, presale: SPreSaleWithCaseSetAndRootAreaResponse, area_tree: SAreaReturn) -> SPreSaleFullResponse:
        presale_dict = presale.model_dump()

        for case in presale_dict['cases']:
            case['areas'] = []
            for area in area_tree:
                if area.case_id and area.case_id == case['id']:
                    case['areas'].append(area)

        result_presale_model = SPreSaleFullResponse.model_validate(
            presale_dict, from_attributes=True
        )
        return result_presale_model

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


#     @classmethod
#     async def find_full_data(cls, presale_id: int) -> dict[str, any] | None:
#         """
#         Основной метод класса - получает полное дерево данных для PreSale
#         """
#         async with async_session_maker() as session:
#             presale = await cls._get_with_immediate_relations(session, presale_id)
#             if not presale:
#                 return None

#             await cls._load_cases_tree(session, presale)
#             return presale
#             return cls._to_dict_with_full_tree(presale)

#     @classmethod
#     async def _get_with_immediate_relations(cls, session, presale_id: int) -> PreSale | None:
#         """
#         Вспомогательный метод класса - загружает PreSale с непосредственными связями
#         """
#         query = select(cls.model).where(cls.model.id == presale_id).options(
#             selectinload(cls.model.cases).selectinload(Case.areas),
#             selectinload(cls.model.cases).selectinload(Case.sets),
#             joinedload(cls.model.preset)
#         )

#         result = await session.execute(query)
#         return result.scalar_one_or_none()

#     @classmethod
#     async def _load_cases_tree(cls, session, presale: 'PreSale') -> None:
#         """
#         Вспомогательный метод класса - загружает дерево cases
#         """
#         for case in presale.cases:
#             for area in case.areas:
#                 await cls._load_tree_recursively(session, area)

#     @classmethod
#     async def _load_tree_recursively(cls, session, area: 'Area') -> None:
#         """
#         Вспомогательный метод для рекурсивной загрузки дерева areas
#         """
#         await session.refresh(area, ['childrens', 'sets'])

#         if area.childrens:
#             for child in area.childrens:
#                 await cls._load_tree_recursively(session, child)

# '''
#     @classmethod
#     def _to_dict_with_full_tree(cls, presale: 'PreSale') -> dict[str, any]:
#         """
#         Преобразует PreSale с полным деревом в словарь
#         """
#         return {
#             'id': presale.id,
#             'name': presale.name,
#             'description': presale.description,
#             'preset': {
#                 'id': presale.preset.id,
#                 'name': presale.preset.name
#             } if presale.preset else None,
#             'cases': [Case._to_dict_with_full_tree(case) for case in presale.cases]
#         }
# '''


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
