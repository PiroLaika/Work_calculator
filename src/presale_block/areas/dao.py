from sqlalchemy import select, or_
from sqlalchemy.orm import selectinload, make_transient
from sqlalchemy.exc import SQLAlchemyError

from src.database import async_session_maker

from src.dao.base import BaseDAO
from src.presale_block.areas.models import Area
from src.presale_block.sets.dao import SetDAO
from src.presale_block.areas.schemas import SAreaBasicReturn, SAreaWithBasicSetReturn, SAreaWithBasicSetAndChildrenReturn
from src.presale_block.sets.schemas import SSetBasicReturn



class AreasDAO(BaseDAO):
    model = Area

    @classmethod
    async def add(cls, parent_id, **values):
        async with async_session_maker() as session:
            async with session.begin():
                if parent_id:
                    basic_parent = await cls._get_basic_area(session, parent_id)
                    new_path = basic_parent.path + str(parent_id) + '.'
                new_instance = cls.model(path = new_path, parent_id=parent_id, **values)
                session.add(new_instance)
                try:
                    await session.commit()
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise e
                return new_instance



    @classmethod
    async def _get_basic_area(cls, session, area_id: int):
        query = select(cls.model).filter(cls.model.id==area_id)

        result = await session.execute(query)
        area = result.scalar_one_or_none()

        return area

    @classmethod
    async def get_area_with_all_childrens(cls, area_id: int):
        async with async_session_maker() as session:
            # Рекурсивный CTE для получения всех дочерних областей
            area_cte = select(Area.id).where(Area.id == area_id).cte(recursive=True)

            area_cte_alias = area_cte.alias()
            children = select(Area.id).where(Area.parent_id == area_cte_alias.c.id)
            area_cte = area_cte.union_all(children)

            # Загружаем все области с их sets и set_equipments
            query = (
                select(Area)
                .join(area_cte, Area.id == area_cte.c.id)
                .options(
                    selectinload(Area.sets).selectinload(SetDAO.model.set_equipments),
                    selectinload(Area.childrens),
                )
                .order_by(Area.id)
            )

            result = await session.execute(query)
            areas = result.scalars().all()

            # Строим дерево областей
            area_map = {area.id: area for area in areas}
            root_area = area_map[area_id]

            return [root_area]

    @classmethod
    async def _get_all_descendants_by_path(
        cls, session, area_ids: list[int]
    ) -> list[SAreaBasicReturn]:
        if not area_ids:
            return []

        # Генерируем паттерны в SQL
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

        query = select(Area).filter(or_(*conditions))

        result = await session.execute(query)
        area_result = result.scalars().all()

        # Приобразуем Area в Pydantic модель
        areas_validate = []
        for area in area_result:
            areas_validate.append(
                SAreaBasicReturn.model_validate(area, from_attributes=True)
            )

        return areas_validate

    @classmethod
    def _build_tree(
        cls, areas: list[SAreaWithBasicSetReturn]
    ) -> list[SAreaWithBasicSetAndChildrenReturn]:
        if not areas:
            return []

        # Группируем по parent_id
        children_by_parent = {}
        for area in areas:
            if area.parent_id not in children_by_parent:
                children_by_parent[area.parent_id] = []
            children_by_parent[area.parent_id].append(area)

        # Находим корневые элементы (те, у которых parent_id is None или нет в словаре)
        root_areas = [area for area in areas if area.parent_id is None]

        # Строим дерево
        tree = []
        for root in root_areas:
            tree.append(cls._build_tree_with_dict(root, children_by_parent))

        return tree

    @classmethod
    def _build_tree_with_dict(
        cls, area: SAreaWithBasicSetReturn, children_by_parent: dict
    ) -> list[SAreaWithBasicSetAndChildrenReturn]:
        """Строим дерево"""
        area_dict = area.model_dump()
        area_dict["children"] = []

        # Добавляем детей если они есть
        if area.id in children_by_parent:
            for child in children_by_parent[area.id]:
                area_dict["children"].append(
                    cls._build_tree_with_dict(child, children_by_parent)
                )

        # Приобразуем Area в Pydantic модель
        areas_validate = SAreaWithBasicSetAndChildrenReturn.model_validate(area_dict, from_attributes=True)

        return areas_validate

    @classmethod
    def _insert_sets_in_areas(
        cls, areas: list[SAreaBasicReturn], sets: list[SSetBasicReturn]
    ) -> list[SAreaWithBasicSetReturn]:
        if not areas:
            return []

        if not sets:
            return areas

        result_areas = []
        for area in areas:
            if not hasattr(area, "sets"):
                area_dict = area.model_dump()
                area_dict["sets"] = []
            # Добавляем sets из переданного списка
            for set in sets:
                if set.area_id and set.area_id == area_dict["id"]:
                    area_dict["sets"].append(set)
            result_areas.append(area_dict)

        # Приобразуем Area в Pydantic модель
        areas_validate = []
        for area in result_areas:
            areas_validate.append(
                SAreaWithBasicSetReturn.model_validate(area, from_attributes=True)
            )

        return areas_validate
