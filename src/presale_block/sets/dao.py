
from sqlalchemy import select, update, or_
from sqlalchemy.orm import joinedload, load_only
from sqlalchemy.exc import SQLAlchemyError 

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.sets.models import Set, SetEquipment
from src.presale_block.sets.schemas import SSetEquipmentAdd, SSetBasicReturn
from src.equipment_block.equipments.dao import EquipmentsDAO
from src.equipment_block.equipments.schemas import SEquipmentCharacteristicOnlyResponse

class SetDAO(BaseDAO):
    model = Set

    @classmethod            
    async def _get_all_set_by_area_ids_and_case_ids(cls, session, area_ids: list[int], case_ids: list[int]) -> list[SSetBasicReturn]:
        if not area_ids and not case_ids:
            return []

        query = select(cls.model).options(load_only(cls.model.id,
                                                    cls.model.area_id,
                                                    cls.model.case_id,
                                                    cls.model.name,
                                                    cls.model.pos_name,
                                                    cls.model.quantity
                                            )
                                ).filter(or_(cls.model.area_id.in_(area_ids), cls.model.case_id.in_(case_ids)))

        result = await session.execute(query)
        result_sets = result.scalars().all()

        #Приобразуем Sets в Pydantic модель
        sets_validate = []
        for set in result_sets:
            sets_validate.append(SSetBasicReturn.model_validate(
        set, from_attributes=True
        ))

        return sets_validate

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
                    update(EquipmentsDAO.model)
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

