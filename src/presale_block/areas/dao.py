from sqlalchemy import select
from sqlalchemy.orm import selectinload, aliased

from src.dao.base import BaseDAO
from src.database import async_session_maker

from src.dao.base import BaseDAO
from src.presale_block.areas.models import Area


from src.presale_block.areas.models import Area
from src.presale_block.sets.models import Set
from src.presale_block.sets.models import SetEquipment
from src.equipment_block.equipments.models import Equipment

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
            recursive_query = select(Area).join(area_alias, Area.parent_id == area_alias.id)
            
            # Объединяем в CTE
            cte = base_query.union_all(recursive_query).cte(recursive=True, name="area_tree")
            
            # Финальный запрос
            area_tree_alias = aliased(Area, cte)
            query = select(area_tree_alias).options(
                selectinload(area_tree_alias.childrens),
                # Дополнительные опции загрузки, если нужны
                selectinload(area_tree_alias.sets)
            )
            
            
            result = await session.execute(query)
            areas = result.scalars().all()
            return areas