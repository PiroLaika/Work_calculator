from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.equipment_block.type_management.type.service import TypeService
from src.equipment_block.type_management.type.schemas import (
    STypeAdd,
    STypeBasicResponse,
    STypePUT,
    STypePATCH,
)


router = APIRouter(prefix="/type", tags=["Работа с типами оборудования"])


@router.get(
    "/list_basic/", summary="Получить все типы оборудования без связанных таблиц"
)
async def get_all_basic_type(
    session: AsyncSession = Depends(get_session),
) -> list[STypeBasicResponse]:
    return await TypeService.get_basic_list(session)


@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить тип")
async def add_type(
    data: STypeAdd, session: AsyncSession = Depends(get_session)
) -> STypeBasicResponse:
    return await TypeService.create_type(session, data)


@router.put("/update_PUT/", summary="Полное обновление типа")
async def update_put_type(
    data: STypePUT, session: AsyncSession = Depends(get_session)
) -> STypeBasicResponse:
    return await TypeService.update_type(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление типа")
async def update_patch_type(
    data: STypePATCH, session: AsyncSession = Depends(get_session)
) -> STypeBasicResponse:
    return await TypeService.update_type(session, data)
