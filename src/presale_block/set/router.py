from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.set.service import SetService, SetEquipmentService
from src.presale_block.set.schemas import SSetInCaseAdd, SSetInAreaAdd, SSetPUT, SSetPATCH, SSetBasicResponse, SSetEquipmentAdd, SSetEquipmentPUT, SSetEquipmentPATCH, SSetEquipmentBasicResponse
from src.users.dependencies import get_current_user


router = APIRouter(prefix="/set", tags=["Работа с сборками оборудования"], dependencies=[Depends(get_current_user)])


@router.get("/get_basic/{set_id}/", summary="Получить сборку по id без связанных таблиц")
async def get_set(set_id:int, session: AsyncSession = Depends(get_session)) -> SSetBasicResponse | None:
    return await SetService.get_by_id(session, set_id)

@router.post("/add_in_case/", status_code=status.HTTP_201_CREATED, summary="Добавить сборку в шкаф")
async def add_set_in_case(
    data: SSetInCaseAdd, session: AsyncSession = Depends(get_session)
) -> SSetBasicResponse:
    return await SetService.create_set(session, data)

@router.post("/add_in_area/", status_code=status.HTTP_201_CREATED, summary="Добавить сборку в другую зону")
async def add_set_in_area(
    data: SSetInAreaAdd, session: AsyncSession = Depends(get_session)
) -> SSetBasicResponse:
    return await SetService.create_set(session, data)

@router.put("/update_PUT/", summary="Полное обновление сборки")
async def update_put_set(
    data: SSetPUT, session: AsyncSession = Depends(get_session)
) -> SSetBasicResponse:
    return await SetService.update_set(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление сборки")
async def update_patch_set(
    data: SSetPATCH, session: AsyncSession = Depends(get_session)
) -> SSetBasicResponse:
    return await SetService.update_set(session, data)
    

@router.post("/set_equipment/add/", status_code=status.HTTP_201_CREATED, summary="Добавить строку в сборку")
async def add_set_equipment(data: SSetEquipmentAdd, session: AsyncSession = Depends(get_session)) -> SSetEquipmentBasicResponse | None:
    return await SetEquipmentService.create_set_equipment(session, data)
    
@router.put("/set_equipment/update_PUT/", summary="Полное обновление строки в сборке")
async def update_put_set_equipment(
    data: SSetEquipmentPUT, session: AsyncSession = Depends(get_session)
) -> SSetEquipmentBasicResponse:
    return await SetEquipmentService.update_set_equipment(session, data)

@router.put("/set_equipment/update_PATCH/", summary="Частичное обновление строки в сборке")
async def update_patch_set_equipment(
    data: SSetEquipmentPATCH, session: AsyncSession = Depends(get_session)
) -> SSetEquipmentBasicResponse:
    return await SetEquipmentService.update_set_equipment(session, data)
