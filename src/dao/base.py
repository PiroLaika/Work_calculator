from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.future import select
from sqlalchemy import update as sqlalchemy_update, delete as sqlalchemy_delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import load_only


class BaseDAO:
    model = None

    @classmethod
    async def find_one_or_none_by_id(
        cls, data_id: int, session: AsyncSession, load_only_fields: list[str] = None
    ) -> any:
        """Найти запись по ID"""
        query = select(cls.model).filter_by(id=data_id)
        if load_only_fields:
            columns = [getattr(cls.model, field) for field in load_only_fields]
            query = query.options(load_only(*columns))
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    async def find_one_or_none(cls, session: AsyncSession, load_only_fields: list[str] = None, **filter_by) -> any:
        """Найти одну запись по фильтру"""
        query = select(cls.model).filter_by(**filter_by)
        if load_only_fields:
            columns = [getattr(cls.model, field) for field in load_only_fields]
            query = query.options(load_only(*columns))
        result = await session.execute(query)
        return result.scalar_one_or_none()

    @classmethod
    async def find_all(cls, session: AsyncSession, load_only_fields: list[str] = None, **filter_by) -> list[any]:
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
        async with session.begin():
            new_instance = cls.model(**values)
            session.add(new_instance)
            try:
                await session.commit()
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
    async def update(cls, filter_by, session: AsyncSession, **values) -> any:
        """Обновить записи по фильтру"""
        async with session.begin():
            query_get = select(cls.model).filter_by(**filter_by)
            result_get = await session.execute(query_get)
            objects_to_update = result_get.scalars().all()

            if not objects_to_update:
                return None if len(list(filter_by.values())) == 1 else []

            # Обновляем поля
            for obj in objects_to_update:
                for key, value in values.items():
                    if hasattr(obj, key):
                        setattr(obj, key, value)

            try:
                await session.commit()

                # Обновляем объекты из БД
                for obj in objects_to_update:
                    await session.refresh(obj)

                # Возвращаем в зависимости от количества
                if len(objects_to_update) == 1:
                    return objects_to_update[0]
                return objects_to_update

            except SQLAlchemyError as e:
                await session.rollback()
                raise e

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
