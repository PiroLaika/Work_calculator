from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.set_equipments.models import SetEquipment
from src.presale_block.set_equipments.schemas import SSetEquipmentAdd
from src.equipment_block.equipments.dao import CharacteristicsDAO
from src.equipment_block.equipments.schemas import SCharacteristicOnly


class SetEquipmentDAO(BaseDAO):
    model = SetEquipment

    @classmethod
    async def add(cls, value: SSetEquipmentAdd):
        async with async_session_maker() as session:
            async with session.begin():
                query = (
                    select(CharacteristicsDAO.model)                    
                    .filter(CharacteristicsDAO.model.equipment_id == value.equipment_id)
                )

                result = await session.execute(query)
                result_dao = result.scalar_one_or_none()

                if result_dao:
                    result_s = SCharacteristicOnly.model_validate(
                        result_dao, from_attributes=True
                    )
                    new_instance = cls.model(**result_s.model_dump(), **value.model_dump())
                else:
                    new_instance = cls.model(**value.model_dump())

                session.add(new_instance)

                try:
                    await session.commit()
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise e
                return new_instance
