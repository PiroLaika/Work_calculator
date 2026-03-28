from fastapi import APIRouter,Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.users.dependencies import get_current_user
from src.equipment_block.company.service import CompanyService
from src.equipment_block.company.schemas import (
    SCompanyAdd,
    SCompanyBasicResponse,
    SCompanyPUT,
    SCompanyPATCH,
)


router = APIRouter(prefix="/company", tags=["Работа с компаниями"], dependencies=[Depends(get_current_user)])


@router.get("/list_basic/", summary="Получить все компании без связанных таблиц")
async def get_all_basic_companys(session: AsyncSession = Depends(get_session)) -> list[SCompanyBasicResponse]:
    return await CompanyService.get_basic_list(session)


@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить компанию")
async def add_company(company: SCompanyAdd, session: AsyncSession = Depends(get_session)) -> SCompanyBasicResponse:
    return await CompanyService.create_company(session, company)


@router.put("/update_PUT/", summary="Полное обновление компании")
async def update_company(data: SCompanyPUT, session: AsyncSession = Depends(get_session)) -> SCompanyBasicResponse:
    return await CompanyService.update_company(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление компании")
async def update_company(data: SCompanyPATCH, session: AsyncSession = Depends(get_session)) -> SCompanyBasicResponse:
    return await CompanyService.update_company(session, data)
