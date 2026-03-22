from sqlalchemy.ext.asyncio import AsyncSession

from src.presale_block.area.dao import AreaDAO
from src.presale_block.case.dao import CaseDAO
from src.presale_block.area.schemas import (
    SAreaInAreaAdd,
    SAreaInCaseAdd,
    SAreaPUT,
    SAreaPATCH,
    SAreaBasicResponse,
)

from src.exceptions import NotFoundException, ValidationException, BusinessException



class AreaService:
    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> SAreaBasicResponse:
        """Получить зону по ID"""

        # Получаем зону
        area = await AreaDAO.find_one_or_none_by_id(session, id)

        # Проверяем, что зона найдена
        if not area:
            raise NotFoundException("Area", id)

        return SAreaBasicResponse.model_validate(area, from_attributes=True)

    @classmethod
    async def create_area(
        cls, session: AsyncSession, data: SAreaInAreaAdd | SAreaInCaseAdd
    ) -> SAreaBasicResponse:


        # Бизнес-проверки
        case_id = None
        parent_id = None
        if hasattr(data, 'case_id'):
            case_id = data.case_id
        if hasattr(data, 'parent_id'):
            parent_id = data.parent_id

        await cls._validate_foreign_keys(session, case_id, parent_id)

        # Создание зоны
        if hasattr(data, 'parent_id'):
            parent = await AreaDAO.find_one_or_none_by_id(session, data.parent_id)
            parent_path = parent.path
            new_data = await AreaDAO.add(session,
                path=parent_path, **data.model_dump()
            )
        else:
            new_data = await AreaDAO.add(session, **data.model_dump())
     
        if not new_data:
            raise BusinessException(
                message="Failed to create area",
                details={"name": data.name},
            )
        

        new_data.path = new_data.path + str(new_data.id) + "."
        return SAreaBasicResponse.model_validate(new_data, from_attributes=True)

    @classmethod
    async def update_area(
        cls, session: AsyncSession, data: SAreaPUT | SAreaPATCH
    ) -> SAreaBasicResponse:
        """Обновить зону"""

        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования зоны
        existing = await AreaDAO.find_one_or_none_by_id(session, data.id)
        if not existing:
            raise NotFoundException("Area", data.id)

        # Выполняем обновление
        try:
            updated = await AreaDAO.update_by_id(session, data.id, **update_values)

            if not updated:
                raise BusinessException(
                    message=f"Database error while updating area",
                    details={"operation": "update"},
                )

            # Возвращаем полные данные
            return await cls.get_by_id(session, data.id)

        except Exception as e:
            raise BusinessException(
                message=f"Database error while updating area",
                details={"operation": "update"},
            )

    @classmethod
    async def _validate_foreign_keys(
        cls, session: AsyncSession, case_id: int | None, parent_id: int | None
    ) -> None:
        """Проверка существования связанных записей"""

        # Проверка presale
        if case_id:
            case = await CaseDAO.find_one_or_none_by_id(session, case_id)
            if not case:
                raise NotFoundException("Case", case_id)

        # Проверка presale
        if parent_id:
            area = await AreaDAO.find_one_or_none_by_id(session, parent_id)
            if not area:
                raise NotFoundException("Area", parent_id)