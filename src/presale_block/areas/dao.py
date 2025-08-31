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
            # Получаем корневую область с предзагруженными детьми
            base_query = select(Area).where(Area.id == area_id).options(
                selectinload(Area.childrens).selectinload(Area.sets),
                selectinload(Area.sets)
            )
            
            result = await session.execute(base_query)
            root_area = result.scalar_one()
            
            # Рекурсивно загружаем всех потомков
            async def load_children_recursively(area):
                if area.childrens:
                    # Загружаем sets для каждого ребенка
                    for child in area.childrens:
                        await session.refresh(child, ['sets', 'childrens'])
                        await load_children_recursively(child)
            
            await load_children_recursively(root_area)
            return [root_area]