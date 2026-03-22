from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.case.dao import CaseDAO
from src.presale_block.presale.dao import PresaleDAO
from src.presale_block.case.schemas import (
    SCaseAdd,
    SCasePUT,
    SCasePATCH,
    SCaseBasicResponse,
)

from src.exceptions import NotFoundException, ValidationException, BusinessException


class CaseService:

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SCaseBasicResponse:
        """Получить шкаф по ID"""

        # Получаем шкаф
        case = await CaseDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что шкаф найден
        if not case:
            raise NotFoundException("Case", id)

        return SCaseBasicResponse.model_validate(case, from_attributes=True)

    @classmethod
    async def create_case(
        cls, session: AsyncSession, data: SCaseAdd
    ) -> SCaseBasicResponse:

        # Бизнес-проверки
        await cls._validate_foreign_keys(session, data.presale_id)

        # Создание шкаф
        new_data = await CaseDAO.add(session, **data.model_dump())

        if not new_data:
            raise BusinessException(
                message="Failed to create case",
                details={"name": data.short_name},
            )

        return SCaseBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_case(
        cls, session: AsyncSession, data: SCasePUT | SCasePATCH
    ) -> SCaseBasicResponse:
        """Обновить шкаф"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования шкафа
        existing = await CaseDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Case", data.id)

        # Выполняем обновление
        try:
            updated = await CaseDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating case",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating case",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, presale_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка presale
        if presale_id:
            presale = await PresaleDAO.find_one_or_none_by_id(session, presale_id)
            if not presale:
                raise NotFoundException("Presale", presale_id)
