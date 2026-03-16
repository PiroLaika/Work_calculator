from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.equipment_block.type_management.group.service import TypeGroupService
from src.equipment_block.type_management.group.schemas import (
    STypeGroupBasicResponse,
    STypeGroupFullResponse,
    STypeGroupAdd,
    STypeGroupUpdate
)


router = APIRouter(prefix="/group", tags=["Работа с группами типов оборудования"])



@router.get("/list/", summary="Получить все группы оборудования без типов")
async def get_all_basic_group_type(
    session: AsyncSession = Depends(get_session)
) -> list[STypeGroupBasicResponse]:
    return await TypeGroupService.get_basic_list(session)


@router.get("/list_full/", summary="Получить все группы c типами оборудования")
async def get_all_full_group_type(
    session: AsyncSession = Depends(get_session)
) -> list[STypeGroupFullResponse]:
    return await TypeGroupService.get_full_list(session)


@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_group(
    data: STypeGroupAdd, session: AsyncSession = Depends(get_session)
) -> STypeGroupBasicResponse:
    return await TypeGroupService.create_group(session, data)


@router.put("/update_put/")
async def update_group(data: STypeGroupUpdate, session: AsyncSession = Depends(get_session)) -> STypeGroupBasicResponse:
    return await TypeGroupService.update_group(session, data)
