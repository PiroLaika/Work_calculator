from sqlalchemy import select, update, or_
from sqlalchemy.orm import joinedload, load_only, selectinload
from sqlalchemy.exc import SQLAlchemyError

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.set.models import Set, SetEquipment
from src.presale_block.set.schemas import SSetEquipmentAdd, SSetFullResponse
from src.equipment_block.equipment.dao import EquipmentDAO
from src.equipment_block.type.dao import TypeDAO
from src.equipment_block.equipment.schemas import SEquipmentCharacteristicOnlyResponse


class SetDAO(BaseDAO):
    model = Set

    @classmethod
    async def _get_all_set_by_area_ids_and_case_ids(
        cls, session, area_ids: list[int], case_ids: list[int]
    ) -> list[SSetFullResponse]:
        if not area_ids and not case_ids:
            return []
        query = (
            select(cls.model)
            .options(
                selectinload(cls.model.set_equipments).options(
                    joinedload(SetEquipmentDAO.model.equipment).options(
                        joinedload(EquipmentDAO.model.company),
                        joinedload(EquipmentDAO.model.unit),
                        joinedload(EquipmentDAO.model.characteristic),
                        joinedload(EquipmentDAO.model.type),
                    )
                )
            )
            .filter(
                or_(cls.model.area_id.in_(area_ids), cls.model.case_id.in_(case_ids))
            )
        )

        result = await session.execute(query)
        result_sets = result.scalars().all()

        # Приобразуем Sets в Pydantic модель
        sets_validate = []
        for set in result_sets:
            sets_validate.append(
                SSetFullResponse.model_validate(set, from_attributes=True)
            )

        return sets_validate


class SetEquipmentDAO(BaseDAO):
    model = SetEquipment
