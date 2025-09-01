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
            # Рекурсивный CTE для получения всех дочерних областей
            area_cte = (
                select(Area.id)
                .where(Area.id == area_id)
                .cte(recursive=True)
            )
            
            area_cte_alias = area_cte.alias()
            children = select(Area.id).where(Area.parent_id == area_cte_alias.c.id)
            area_cte = area_cte.union_all(children)
            
            # Загружаем все области с их sets и set_equipments
            query = (
                select(Area)
                .join(area_cte, Area.id == area_cte.c.id)
                .options(
                    selectinload(Area.sets).selectinload(Set.set_equipments),
                    selectinload(Area.childrens)
                )
                .order_by(Area.id)
            )
            
            result = await session.execute(query)
            areas = result.scalars().all()
            
            # Строим дерево областей
            area_map = {area.id: area for area in areas}
            root_area = area_map[area_id]
            
            return [root_area]