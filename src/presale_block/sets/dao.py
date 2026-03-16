from sqlalchemy import select, update, or_
from sqlalchemy.orm import joinedload, load_only, selectinload
from sqlalchemy.exc import SQLAlchemyError

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.sets.models import Set, SetEquipment
from src.presale_block.sets.schemas import SSetEquipmentAdd, SSetReturn
from src.equipment_block.equipment.dao import EquipmentDAO
from src.equipment_block.type_management.type.dao import TypeDAO
from src.equipment_block.equipment.schemas import SEquipmentCharacteristicOnlyResponse


class SetDAO(BaseDAO):
    model = Set

    @classmethod
    async def _get_all_set_by_area_ids_and_case_ids(
        cls, session, area_ids: list[int], case_ids: list[int]
    ) -> list[SSetReturn]:
        if not area_ids and not case_ids:
            return []        
        query = (
            select(cls.model)
            .options(
                selectinload(cls.model.set_equipments)
                .joinedload(SetEquipmentDAO.model.equipment)
                .load_only(
                    EquipmentDAO.model.id,
                    EquipmentDAO.model.art,
                    EquipmentDAO.model.name,
                    EquipmentDAO.model.company_id,
                    EquipmentDAO.model.unit_id,
                    EquipmentDAO.model.type_id,                    
                    EquipmentDAO.model.popularity
                )
                .joinedload(EquipmentDAO.model.company)
            )
            .options(
                selectinload(cls.model.set_equipments)
                .joinedload(SetEquipmentDAO.model.equipment)
                .load_only(
                    EquipmentDAO.model.id,
                    EquipmentDAO.model.art,
                    EquipmentDAO.model.name,
                    EquipmentDAO.model.company_id,
                    EquipmentDAO.model.unit_id,
                    EquipmentDAO.model.type_id,                    
                    EquipmentDAO.model.popularity
                )
                .joinedload(EquipmentDAO.model.unit)
            )
            .options(
                selectinload(cls.model.set_equipments)
                .joinedload(SetEquipmentDAO.model.equipment)
                .load_only(
                    EquipmentDAO.model.id,
                    EquipmentDAO.model.art,
                    EquipmentDAO.model.name,
                    EquipmentDAO.model.company_id,
                    EquipmentDAO.model.unit_id,
                    EquipmentDAO.model.type_id,                    
                    EquipmentDAO.model.popularity
                )
                .joinedload(EquipmentDAO.model.characteristic)
            )
            .options(
                selectinload(cls.model.set_equipments)
                .joinedload(SetEquipmentDAO.model.equipment)
                .load_only(
                    EquipmentDAO.model.id,
                    EquipmentDAO.model.art,
                    EquipmentDAO.model.name,
                    EquipmentDAO.model.company_id,
                    EquipmentDAO.model.unit_id,
                    EquipmentDAO.model.type_id,                    
                    EquipmentDAO.model.popularity
                )
                .joinedload(EquipmentDAO.model.type)
                .load_only(
                    TypeDAO.model.id, TypeDAO.model.description, TypeDAO.model.name, TypeDAO.model.group_id
                )
            )
            .filter(
                or_(cls.model.area_id.in_(area_ids), cls.model.case_id.in_(case_ids))
            )
        )

        result = await session.execute(query)
        result_sets = result.scalars().all()

        print(result_sets)
        # Приобразуем Sets в Pydantic модель
        sets_validate = []
        for set in result_sets:
            sets_validate.append(SSetReturn.model_validate(set, from_attributes=True))

        return sets_validate


class SetEquipmentDAO(BaseDAO):
    model = SetEquipment

    @classmethod
    async def add(cls, value: SSetEquipmentAdd):
        async with async_session_maker() as session:
            async with session.begin():
                query = (
                    select(EquipmentDAO.model)
                    .options(joinedload(EquipmentDAO.model.characteristic))
                    .filter(EquipmentDAO.model.id == value.equipment_id)
                )

                result = await session.execute(query)
                result_dao = result.scalar_one_or_none()
                
                result_equipment = SEquipmentCharacteristicOnlyResponse.model_validate(
                    result_dao, from_attributes=True
                )

                if result_equipment.characteristic is not None:                    
                    new_instance = cls.model(
                          
                        **result_equipment.characteristic.model_dump(),
                        **value.model_dump()
                    )
                else:                    
                    new_instance = cls.model(**value.model_dump())
                    print()

                popularity = {"popularity": result_equipment.popularity + 1}

                query_update_popularity = (
                    update(EquipmentDAO.model)
                    .where(EquipmentDAO.model.id == value.equipment_id)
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
