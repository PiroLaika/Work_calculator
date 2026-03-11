from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.future import select
from sqlalchemy import update as sqlalchemy_update, delete as sqlalchemy_delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import load_only


class BaseDAO:
    model = None

    @classmethod
    async def find_one_or_none_by_id(
        cls, session: AsyncSession, data_id: int, fields: list[str] = None
    ) -> any:
        """Найти запись по ID"""
        query = select(cls.model).filter_by(id=data_id)
        if fields:
            columns = [getattr(cls.model, field) for field in fields]
            query = query.options(load_only(*columns))
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    async def find_one_or_none(
        cls, session: AsyncSession, load_only_fields: list[str] = None, **filter_by
    ) -> any:
        """Найти одну запись по фильтру"""
        query = select(cls.model).filter_by(**filter_by)
        if load_only_fields:
            columns = [getattr(cls.model, field) for field in load_only_fields]
            query = query.options(load_only(*columns))
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    async def find_all(
        cls, session: AsyncSession, load_only_fields: list[str] = None, **filter_by
    ) -> list[any]:
        """Найти все записи по фильтру"""
        query = select(cls.model).filter_by(**filter_by)
        if load_only_fields:
            columns = [getattr(cls.model, field) for field in load_only_fields]
            query = query.options(load_only(*columns))
        result = await session.execute(query)
        return result.scalars().all()

    @classmethod
    async def add(cls, session: AsyncSession, **values):
        """Добавить новую запись"""

        new_instance = cls.model(**values)
        session.add(new_instance)
        try:
            await session.flush()
            await session.refresh(new_instance)
            return new_instance
        except SQLAlchemyError as e:
            await session.rollback()
            raise e

    @classmethod
    async def add_many(cls, instances: list[dict], session: AsyncSession) -> list[any]:
        """Добавить несколько записей"""
        async with session.begin():
            new_instances = [cls.model(**values) for values in instances]
            session.add_all(new_instances)
            try:
                await session.commit()
                for instance in new_instances:
                    await session.refresh(instance)
                return new_instances
            except SQLAlchemyError as e:
                await session.rollback()
                raise e

    @classmethod
    async def update(
        cls, session: AsyncSession, filter_by: dict[str, any], **values
    ) -> int:
        """Обновить записи по фильтру"""
        query = (
            sqlalchemy_update(cls.model)
            .where(*[getattr(cls.model, k) == v for k, v in filter_by.items()])
            .values(**values)
            .execution_options(synchronize_session="fetch")
        )
        result = await session.execute(query)
        return result.rowcount

    @classmethod
    async def update_by_id(cls, session: AsyncSession, record_id: int, **values) -> int:
        """Обновить запись по ID"""
        return await cls.update(session, {"id": record_id}, **values)

    @classmethod
    async def delete(
        cls, session: AsyncSession, delete_all: bool = False, **filter_by
    ) -> int:
        """Удалить записи по фильтру"""
        if delete_all is False:
            if not filter_by:
                raise ValueError(
                    "Необходимо указать хотя бы один параметр для удаления."
                )
        async with session.begin():
            query = sqlalchemy_delete(cls.model).filter_by(**filter_by)
            result = await session.execute(query)
            try:
                await session.commit()
                return result.rowcount
            except SQLAlchemyError as e:
                await session.rollback()
                raise e
