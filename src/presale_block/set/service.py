from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.set.dao import SetDAO
from src.presale_block.area.dao import AreaDAO
from src.presale_block.case.dao import CaseDAO
from src.presale_block.set.schemas import (
    SSetInAreaAdd,
    SSetInCaseAdd,
    SSetPUT,
    SSetPATCH,
    SSetBasicResponse,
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
            case = await SetDAO.find_one_or_none_by_id(session, case_id)
            if not case:
                raise NotFoundException("Set", case_id)
        

class SetEquipmentService:
    pass