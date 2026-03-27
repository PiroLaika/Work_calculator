from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.set.dao import SetDAO, SetEquipmentDAO
from src.presale_block.area.dao import AreaDAO
from src.presale_block.case.dao import CaseDAO
from src.equipment_block.equipment.dao import EquipmentDAO, CharacteristicDAO
from src.presale_block.set.schemas import (
    SSetInAreaAdd,
    SSetInCaseAdd,
    SSetPUT,
    SSetPATCH,
    SSetBasicResponse,
    SSetEquipmentAdd,
    SSetEquipmentPUT,
    SSetEquipmentPATCH,
    SSetEquipmentBasicResponse
)

from src.exceptions import NotFoundException, ValidationException, BusinessException



class SetService:
    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SSetBasicResponse:
        """Получить сборку по ID"""

        # Получаем сборку
        set_obj = await SetDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что сборка найдена
        if not set_obj:
            raise NotFoundException("Set", id)

        return SSetBasicResponse.model_validate(set_obj, from_attributes=True)


    @classmethod
    async def create_set(
        cls, session: AsyncSession, data: SSetInAreaAdd | SSetInCaseAdd
    ) -> SSetBasicResponse:

        # Бизнес-проверки
        area_id = None
        case_id = None
        if hasattr(data, 'area_id'):
            area_id = data.area_id
        if hasattr(data, 'case_id'):
            case_id = data.case_id

        await cls._validate_foreign_keys(session, area_id, case_id)

        # Создание сборки
        new_data = await SetDAO.add(session, **data.model_dump())
    
        if not new_data:
            raise BusinessException(
                message="Failed to create set",
                details={"name": data.name},
            )
        
        return SSetBasicResponse.model_validate(new_data, from_attributes=True)


    @classmethod
    async def update_set(
        cls, session: AsyncSession, data: SSetPUT | SSetPATCH
    ) -> SSetBasicResponse:
        """Обновить сборку"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования сборки
        existing = await SetDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Set", data.id)

        # Выполняем обновление
        try:
            updated = await SetDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating set",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating set",
                details={"operation": "update"},
            )


    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, area_id: int | None, case_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка зоны
        if area_id:
            area = await AreaDAO.find_one_or_none_by_id(session, area_id)
            if not area:
                raise NotFoundException("Area", area_id)

        # Проверка шкаф
        if case_id:
            case = await CaseDAO.find_one_or_none_by_id(session, case_id)
            if not case:
                raise NotFoundException("Set", case_id)
        

class SetEquipmentService:

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SSetEquipmentBasicResponse:
        """Получить set_equipment по ID"""

        # Получаем set_equipment
        obj = await SetEquipmentDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что set_equipment найден
        if not obj:
            raise NotFoundException("Set equipment", id)

        return SSetEquipmentBasicResponse.model_validate(obj, from_attributes=True)

    @classmethod
    async def create_set_equipment(
        cls, session: AsyncSession, data: SSetEquipmentAdd
    ) -> SSetEquipmentBasicResponse:

        # Бизнес-проверки
        equipment_id = None
        if hasattr(data, 'equipment_id'):
            equipment_id = data.equipment_id

        await cls._validate_foreign_keys(session, data.set_id, equipment_id)

        # Подготавливаем данные
        equipment_data = data.model_dump()

        # Ищем характеристики оборудования
        characteristics = await CharacteristicDAO.find_one_or_none(session, equipment_id=data.equipment_id)

        if characteristics:
            char_dict = {
                'DI': characteristics.DI,
                'DO': characteristics.DO,
                'AI': characteristics.AI,
                'AO': characteristics.AO,
                'RTD': characteristics.RTD,
                'AIR': characteristics.AIR,
                'WT': characteristics.WT,
                'protocol': characteristics.protocol,
                'PS': characteristics.PS,
                'U': characteristics.U,
                'I': characteristics.I,
                'P': characteristics.P,
                'type': characteristics.type
            }

            # Добавляем только не-None значения
            char_dict = {k: v for k, v in char_dict.items() if v is not None}
            equipment_data.update(char_dict)

        # Создаем запись
        new_data = await SetEquipmentDAO.add(session, **equipment_data)

        if not new_data:
            raise BusinessException(
                message="Failed to create set_equipment",
                details={"set_id": data.set_id},
            )
        
        return SSetEquipmentBasicResponse.model_validate(new_data, from_attributes=True)


    @classmethod
    async def update_set_equipment(
        cls, session: AsyncSession, data: SSetEquipmentPUT | SSetEquipmentPATCH
    ) -> SSetEquipmentBasicResponse:
        """Обновить строку в сборке оборудования"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования строки в таблице set_equipment
        existing = await SetEquipmentDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Set equipment", data.id)

        # Бизнес-проверки
        set_id = None
        equipment_id = None

        if hasattr(data, 'set_id'):
            set_id = data.set_id
        if hasattr(data, 'equipment_id'):
            equipment_id = data.equipment_id
        await cls._validate_foreign_keys(session, set_id, equipment_id)

        # Выполняем обновление
        try:
            updated = await SetEquipmentDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating set_equipment",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating set",
                details={"operation": "update"},
            )


    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, set_id: int | None, equipment_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка сборки
        if set_id:
            set = await SetDAO.find_one_or_none_by_id(session, set_id)
            if not set:
                raise NotFoundException("Set", set_id)

        # Проверка шкаф
        if equipment_id:
            equipment = await EquipmentDAO.find_one_or_none_by_id(session, equipment_id)
            if not equipment:
                raise NotFoundException("Equipment", equipment_id)