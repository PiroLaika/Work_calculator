from sqlalchemy import select, or_
from sqlalchemy.orm import selectinload, make_transient
from sqlalchemy.exc import SQLAlchemyError

from src.database import async_session_maker

from src.dao.base import BaseDAO
from src.presale_block.area.models import Area
from src.presale_block.set.dao import SetDAO
from src.presale_block.area.schemas import SAreaBasicReturn, SAreaWithSetReturn, SAreaReturn
from src.presale_block.set.schemas import SSetReturn




class AreaDAO(BaseDAO):
    model = Area

    @classmethod
    async def add(cls, parent_id: int | None = None, **values):
        async with async_session_maker() as session:
            async with session.begin():                
                if parent_id:
                    basic_parent = await cls._get_basic_area(session, parent_id)
                    new_path = basic_parent.path + str(parent_id) + '.'
                    new_instance = cls.model(path = new_path, parent_id=parent_id, **values)
                else:
                    new_instance = cls.model(**values)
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

    
