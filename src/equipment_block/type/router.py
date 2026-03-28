from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.users.dependencies import get_current_user
from src.equipment_block.type.service import TypeService, TypeGroupService
from src.equipment_block.type.schemas import (
    STypeAdd,
    STypeBasicResponse,
    STypePUT,
    STypePATCH,
    STypeGroupAdd,
    STypeGroupBasicResponse,
    STypeGroupFullResponse,
    STypeGroupPUT,
    STypeGroupPATCH,
)


router = APIRouter(prefix="/type", tags=["Работа с типами оборудования"], dependencies=[Depends(get_current_user)])


#   Типы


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

@router.put("/update_PUT/", summary="Частичное обновление типа")
async def update_put_type(
    data: STypePUT, session: AsyncSession = Depends(get_session)
) -> STypeBasicResponse:
    return await TypeService.update_type(session, data)

@router.put("/update_PATCH/", summary="Частичное обновление типа")
async def update_patch_type(
    data: STypePATCH, session: AsyncSession = Depends(get_session)
) -> STypeBasicResponse:
    return await TypeService.update_type(session, data)


#   Группы типов


@router.get("/group/list/", summary="Получить все группы оборудования без типов")
async def get_all_basic_group_type(
    session: AsyncSession = Depends(get_session),
) -> list[STypeGroupBasicResponse]:
    return await TypeGroupService.get_basic_list(session)


@router.get("/group/list_full/", summary="Получить все группы c типами оборудования")
async def get_all_full_group_type(
    session: AsyncSession = Depends(get_session),
) -> list[STypeGroupFullResponse]:
    return await TypeGroupService.get_full_list(session)


@router.post("/group/add/", status_code=status.HTTP_201_CREATED)
async def add_group(
    data: STypeGroupAdd, session: AsyncSession = Depends(get_session)
) -> STypeGroupBasicResponse:
    return await TypeGroupService.create_group(session, data)


@router.put("/group/update_put/")
async def update_group_put(
    data: STypeGroupPUT, session: AsyncSession = Depends(get_session)
) -> STypeGroupBasicResponse:
    return await TypeGroupService.update_group(session, data)


@router.put("/group/update_patch/")
async def update_group_patch(
    data: STypeGroupPATCH, session: AsyncSession = Depends(get_session)
) -> STypeGroupBasicResponse:
    return await TypeGroupService.update_group(session, data)
