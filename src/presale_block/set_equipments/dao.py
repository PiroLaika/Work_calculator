from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from sqlalchemy import update as sqlalchemy_update

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.set_equipments.models import SetEquipment
from src.presale_block.set_equipments.schemas import SSetEquipmentAdd
from src.equipment_block.equipments.dao import EquipmentsDAO
from src.equipment_block.equipments.schemas import SEquipmentCharacteristicOnlyResponse


class SetEquipmentDAO(BaseDAO):
    model = SetEquipment

    @classmethod
    async def add(cls, value: SSetEquipmentAdd):
        async with async_session_maker() as session:
            async with session.begin():
                query = (
                    select(EquipmentsDAO.model)
                    .options(joinedload(EquipmentsDAO.model.characteristic))
                    .filter(EquipmentsDAO.model.id == value.equipment_id)
                )

                result = await session.execute(query)
                result_dao = result.scalar_one_or_none()                

                result_equipment = SEquipmentCharacteristicOnlyResponse.model_validate(
                    result_dao, from_attributes=True
                )

                if result_equipment.characteristic:
                    new_instance = cls.model(**result_equipment.characteristic.model_dump(), **value.model_dump())
                else:
                    new_instance = cls.model(**value.model_dump())
                    
                popularity = {'popularity': result_equipment.popularity + 1}
                
                query_update_popularity = (
                    sqlalchemy_update(EquipmentsDAO.model)
                    .where(EquipmentsDAO.model.id == value.equipment_id)
                    .values(popularity)
                    .execution_options(synchronize_session="fetch")
                )

                result = await session.execute(query_update_popularity)
                
                session.add(new_instance)

                try:
                    await session.commit()
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise e
                return new_instance
