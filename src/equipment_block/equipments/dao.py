from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import update as sqlalchemy_update, delete as sqlalchemy_delete

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.equipments.models import Equipment, Characteristic
from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.equipments.schemas import (
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
)


class EquipmentsDAO(BaseDAO):
    model = Equipment

    @classmethod
    async def find_basic_equipments(cls) -> list[SEquipmentBasicResponse]:
        async with async_session_maker() as session:
            query = select(cls.model).options(
                load_only(
                    cls.model.id,
                    cls.model.name,
                    cls.model.art,
                    cls.model.popularity,
                    cls.model.company_id,
                    cls.model.type_id,
                    cls.model.unit_id,
                )
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()
            result_s = [
                SEquipmentBasicResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s

    @classmethod
    async def find_full_data(cls) -> list[SEquipmentFullResponse]:
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(joinedload(cls.model.company))
                .options(joinedload(cls.model.unit))
                .options(joinedload(cls.model.characteristic))
                .options(joinedload(cls.model.type).load_only(TypesDAO.model.id, TypesDAO.model.name, TypesDAO.model.description, TypesDAO.model.group_id))
                
            )
            result = await session.execute(query)
            result_dao = result.scalars().all()

            if not result_dao:
                return []
            result_s = [
                SEquipmentFullResponse.model_validate(row, from_attributes=True)
                for row in result_dao
            ]
            return result_s

    @classmethod
    async def find_full_data_by_filter(cls, **filter_by) -> list[SEquipmentFullResponse]:
        async with async_session_maker() as session:
            query = (
                select(cls.model)
                .options(
                    joinedload(cls.model.company),
                    joinedload(cls.model.unit), 
                    joinedload(cls.model.type),
                    joinedload(cls.model.characteristic),
                    joinedload(cls.model.type).load_only(TypesDAO.model.id, TypesDAO.model.name, TypesDAO.model.description, TypesDAO.model.group_id)
                )
                .filter_by(**filter_by)
            )
            result = await session.execute(query)
            result_dao = result.unique().scalars().all()
            return result_dao

        
    @classmethod
    async def add_equipments_with_characteristic(cls, equipment, characteristic):
        async with async_session_maker() as session:            
            async with session.begin():                
                try:
                    print('/n/n/n', equipment)
                    new_equipment = cls.model(**equipment)
                    session.add(new_equipment)
                    await session.flush()  # Получаем ID без коммита

                    new_characteristic = None
                    if characteristic:
                        characteristic_data = characteristic.copy()
                        characteristic_data['equipment_id'] = new_equipment.id
                        new_characteristic = CharacteristicsDAO.model(**characteristic_data)
                        session.add(new_characteristic)
                    

                    await session.commit()
                    
                    result = {
                    **new_equipment.__dict__,
                    'characteristic': new_characteristic
                }
                    return result
                
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise e
    
    @classmethod
    async def update_equipments_with_characteristic(cls, filter_by, characteristic, **values):
        async with async_session_maker() as session:
            async with session.begin():

                query_get_characteristic = select(CharacteristicsDAO.model).filter_by(equipment_id = filter_by['id'])
                result_get_characteristic = await session.execute(query_get_characteristic)
                result_characteristic_data = result_get_characteristic.scalar_one_or_none()

                query_equipment = (
                    sqlalchemy_update(cls.model)
                    .where(*[getattr(cls.model, k) == v for k, v in filter_by.items()])
                    .values(**values)
                    .execution_options(synchronize_session="fetch")
                )
                result_equipment = await session.execute(query_equipment)

                new_characteristic = []
                if not result_characteristic_data and characteristic:
                    new_characteristic_data = characteristic.copy()                    
                    new_characteristic = CharacteristicsDAO.model(**new_characteristic_data.model_dump())
                    session.add(new_characteristic)
                elif result_characteristic_data and not characteristic:
                    query_delete_characteristic = sqlalchemy_delete(CharacteristicsDAO.model).filter_by(equipment_id = filter_by['id'])
                    new_characteristic = await session.execute(query_delete_characteristic)
                elif result_characteristic_data and characteristic:
                    new_characteristic_data = characteristic.copy()                    
                    query_update_characteristic = (
                    sqlalchemy_update(CharacteristicsDAO.model)
                    .filter_by(equipment_id = filter_by['id'])
                    .values(**new_characteristic_data.model_dump())
                    .execution_options(synchronize_session="fetch")
                )
                    new_characteristic = await session.execute(query_update_characteristic)

                try:
                    await session.commit()
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise e
                return [result_equipment.rowcount, new_characteristic]


class CharacteristicsDAO(BaseDAO):
    model = Characteristic
