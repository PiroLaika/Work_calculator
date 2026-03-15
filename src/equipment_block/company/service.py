from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from src.equipment_block.company.dao import CompanyDAO
from src.equipment_block.company.schemas import (
    SCompanyAdd,
    SCompanyPUT,
    SCompanyPATCH,
    SCompanyBasicResponse,
)
from src.exceptions import NotFoundException, ValidationException, BusinessException


class CompanyService:

    @classmethod
    async def get_basic_list(cls, session: AsyncSession) -> List[SCompanyBasicResponse]:
        """Получить базовый список компаний"""
        companies = await CompanyDAO.find_all(session)

        return [
            SCompanyBasicResponse.model_validate(company, from_attributes=True)
            for company in companies
        ]

    @classmethod
    async def get_by_id(
        cls, session: AsyncSession, company_id: int
    ) -> SCompanyBasicResponse:
        """Получить компанию по ID"""

        # Получаем компанию

        company = await CompanyDAO.find_one_or_none_by_id(session, company_id)

        # Проверяем, что компания найдена
        if not company:
            raise NotFoundException("Company", company_id)

        return SCompanyBasicResponse.model_validate(company, from_attributes=True)

    @classmethod
    async def create_company(
        cls, session: AsyncSession, data: SCompanyAdd
    ) -> SCompanyBasicResponse:

        # Проверка short_name и full_name
        await cls._validate_unique_names(session, data.short_name, data.full_name)

        # Создание компании
        new_company = await CompanyDAO.add(session, **data.model_dump())

        if not new_company:
            raise BusinessException(
                message="Failed to create company",
                details={"short_name": data.short_name},
            )

        return SCompanyBasicResponse.model_validate(new_company, from_attributes=True)

    @classmethod
    async def update_company(
        cls, session: AsyncSession, data: SCompanyPUT | SCompanyPATCH
    ) -> SCompanyBasicResponse:
        """Обновить компанию"""
        # Проверка наличия данных для обновления
        update_values = data.model_dump(exclude={"id"}, exclude_none=True)

        if not update_values:
            raise ValidationException(
                message="No data to update",
                errors={"data": "At least one field must be provided"},
            )

        # Проверка существования компании
        existing = await CompanyDAO.find_one_or_none_by_id(
            session, data.id, fields=["id"]
        )
        if not existing:
            raise NotFoundException("Company", data.id)

        # Валидация данных
        await cls._validate_company_data(session, update_values, data.id)

        # 4. Проверка уникальности short_name при обновлении
        if "short_name" in update_values:
            existing = await CompanyDAO.find_one_or_none(
                session, fields=["id"], short_name=update_values["short_name"]
            )
            if existing and existing.id != data.id:
                raise ValidationException(
                    message=f"Company with short name '{update_values['short_name']}' already exists",
                    errors={"short_name": "Already exists"},
                )

        # 5. Выполнение обновления
        updated = await CompanyDAO.update_company(session, data.id, **update_values)

        if updated == 0:
            raise BusinessException(
                message="Failed to update company", details={"company_id": data.id}
            )

        return {"message": "Описание компании успешно обновлено!", "data": data}


    @classmethod
    async def _validate_unique_names(
        cls, session: AsyncSession, short_name: str, full_name: str
    ) -> None:
        """Валидации данных компании"""

        existing_short_name = await CompanyDAO.find_one_or_none(
            session, short_name=short_name
        )

        if existing_short_name:
            raise ValidationException(
                message=f"Company with short name '{short_name}' already exists",
                errors={"short_name": "Already exists"},
            )

        existing_full_name = await CompanyDAO.find_one_or_none(
            session, full_name=full_name
        )

        if existing_full_name:
            raise ValidationException(
                message=f"Company with full name '{full_name}' already exists",
                errors={"full_name": "Already exists"},
            )
