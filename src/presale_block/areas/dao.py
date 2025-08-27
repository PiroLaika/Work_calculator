from sqlalchemy import select
from sqlalchemy.orm import selectinload, aliased

from src.dao.base import BaseDAO
from src.database import async_session_maker

from src.dao.base import BaseDAO
from src.presale_block.areas.models import Area


class AreasDAO(BaseDAO):
    model = Area

    @classmethod
    async def get_area_with_all_childrens(cls, area_id: int):
        async with async_session_maker() as session:
            # Создаем рекурсивный CTE
            area_alias = aliased(Area, name="area_alias")

            # Базовый случай
            base_query = select(Area).where(Area.id == area_id)

            # Рекурсивный случай
            recursive_query = select(Area).join(
                area_alias, Area.parent_id == area_alias.id
            )

            # Объединяем в CTE
            cte = base_query.union_all(recursive_query).cte(
                recursive=True, name="area_tree"
            )

            # Получаем все ID областей из дерева
            area_tree_alias = aliased(Area, cte)
            area_query = select(area_tree_alias.id)

            area_result = await session.execute(area_query)
            area_ids = [area_id for (area_id,) in area_result.all()]

            return area_ids
