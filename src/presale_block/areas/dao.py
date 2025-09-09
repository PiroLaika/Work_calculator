from sqlalchemy import select, or_
from sqlalchemy.orm import selectinload, make_transient

from src.dao.base import BaseDAO
from src.database import async_session_maker

from src.dao.base import BaseDAO
from src.presale_block.areas.models import Area
from src.presale_block.sets.models import Set

class AreasDAO(BaseDAO):
    model = Area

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
                    selectinload(Area.sets).selectinload(Set.set_equipments),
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
    ) -> list[Area]:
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
        return result.scalars().all()


    @classmethod
    def _build_tree(cls, areas: list[Area]) -> list[dict]:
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
    def _build_tree_with_dict(cls, area: Area, children_by_parent: dict) -> dict:
        """Строим дерево"""
        node = {
            "id": area.id,
            "name": area.name,
            "pos_name": area.pos_name,
            "description": area.description,
            "path": area.path,
            "level": area.level,
            "parent_id": area.parent_id,
            "case_id": area.case_id,
            "children": [],
        }

        # Добавляем детей если они есть
        if area.id in children_by_parent:
            for child in children_by_parent[area.id]:
                node["children"].append(
                    cls._build_tree_with_dict(child, children_by_parent)
                )

        return node

    @classmethod
    def _insert_sets_in_areas(cls, areas: list[Area], sets: list[Set]) -> list[Area]:
        if not areas:
            return []
        
        if not sets:
            return areas

        result_areas =[]
        for area in areas:
            new_area = Area(
                id=area.id,
                name=area.name,
                pos_name=area.pos_name,
                description=area.description,
                case_id=area.case_id,
                path=area.path,
                parent_id=area.parent_id
            )
            new_area.sets = []
            new_area.childrens = []



            # Добавляем sets из переданного списка
            for set_obj in sets:
                if set_obj.area_id and set_obj.area_id == area.id:
                    # Создаем полную копию Set с set_equipments
                    new_set = Set(
                        id=set_obj.id,
                        name=set_obj.name,
                        pos_name=set_obj.pos_name,
                        quantity=set_obj.quantity,
                        area_id=set_obj.area_id,
                        case_id=set_obj.case_id,
                    )
                    
               
                    new_area.sets.append(new_set)
            
            result_areas.append(new_area)
            
        return result_areas
            
