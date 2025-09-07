from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload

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
    async def find_full_data(cls, presale_id: int):
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(
                    selectinload(cls.model.cases)
                    .selectinload(Case.areas)
                )
                .filter(cls.model.id == presale_id)
            )

            result = await session.execute(query)
            result_dao = result.scalar_one_or_none()
            
            if not result_dao:
                return None

            # Собираем ID всех root areas
            root_areas_ids = [
                area.id 
                for case in result_dao.cases 
                for area in case.areas
            ]

            # Получаем всех потомков через path
            all_descendants = await cls.get_all_descendants_by_path(session, root_areas_ids)
            
            # Включаем также root areas в общий список
            all_areas = []
            for case in result_dao.cases:
                all_areas.extend(case.areas)
            all_areas.extend(all_descendants)
            
            # Строим дерево
            area_tree = cls.build_tree_optimized(all_areas)
            
            return {
                "presale": result_dao,
                "area_tree": area_tree,
                "total_areas": len(all_areas),
                "root_areas_count": len(root_areas_ids),
                "descendants_count": len(all_descendants)
            }

    @classmethod
    async def get_all_descendants_by_path(cls, session, area_ids: list[int]) -> list[Area]:
        """Optimized version with single query using path patterns"""
        if not area_ids:
            return []
        
        # Создаем подзапрос для получения path нужных areas
        from sqlalchemy import func, case
        
        # Альтернативный подход: генерируем паттерны в SQL
        patterns = []
        for area_id in area_ids:
            # Для каждого area_id создаем два возможных паттерна
            patterns.append(f"{area_id}.%")  # Для root areas
            patterns.append(f"%.{area_id}.%")  # Для nested areas
        
        # Уникальные паттерны
        unique_patterns = list(set(patterns))
        
        # Создаем условия
        conditions = []
        for pattern in unique_patterns:
            conditions.append(Area.path.like(pattern))
        
        # Также включаем прямых детей
        conditions.append(Area.parent_id.in_(area_ids))
        
        from sqlalchemy import or_
        query = select(Area).filter(or_(*conditions))
        
        result = await session.execute(query)
        return result.scalars().all()

    @classmethod
    def build_tree_optimized(cls, areas: list[Area]) -> list[dict]:
        """Optimized tree building with pre-processing"""
        if not areas:
            return []
        
        # Группируем по parent_id
        children_by_parent = {}
        for area in areas:
            if area.parent_id not in children_by_parent:
                children_by_parent[area.parent_id] = []
            children_by_parent[area.parent_id].append(area)
        
        # Находим корневые элементы (те, у которых parent_id is None или нет в словаре)
        root_areas = [
            area for area in areas 
            if area.parent_id is None or area.parent_id not in [a.id for a in areas]
        ]
        
        # Строим дерево
        tree = []
        for root in root_areas:
            tree.append(cls._build_tree_with_dict(root, children_by_parent))
        
        return tree

    @classmethod
    def _build_tree_with_dict(cls, area: Area, children_by_parent: dict) -> dict:
        """Build tree using pre-grouped children"""
        node = {
            "id": area.id,
            "name": area.name,
            "pos_name": area.pos_name,
            "description": area.description,
            "path": area.path,
            "level": area.level,
            "parent_id": area.parent_id,
            "case_id": area.case_id,
            "children": []
        }
        
        # Добавляем детей если они есть
        if area.id in children_by_parent:
            for child in children_by_parent[area.id]:
                node["children"].append(cls._build_tree_with_dict(child, children_by_parent))
        
        return node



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
