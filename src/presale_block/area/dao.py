from sqlalchemy import select, or_
from sqlalchemy.orm import selectinload, make_transient
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from src.dao.base import BaseDAO
from src.presale_block.area.models import Area
from src.presale_block.set.dao import SetDAO
from src.presale_block.area.schemas import SAreaBasicResponse


class AreaDAO(BaseDAO):
    model = Area

    @classmethod
    async def _get_all_descendants_by_path(
        cls, session: AsyncSession, area_ids: list[int]
    ) -> list[SAreaBasicResponse]:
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
                SAreaBasicResponse.model_validate(area, from_attributes=True)
            )

        return areas_validate
