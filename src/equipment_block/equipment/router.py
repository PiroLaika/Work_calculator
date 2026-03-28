from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.users.dependencies import get_current_user
from src.equipment_block.equipment.service import EquipmentService
from src.equipment_block.equipment.schemas import (
    SEquipmentAdd,
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
    SEquipmentPUT,
    SEquipmentPATCH,
    SEquipmentWithCharacteristicAdd,
    SEquipmentWithCharacteristicUpdate,
)


router = APIRouter(prefix="/equipment", tags=["Работа с оборудованием"], dependencies=[Depends(get_current_user)])


@router.get("/list_basic/", summary="Получить все оборудование без связанных таблиц")
async def get_all_basic_equipments(
    session: AsyncSession = Depends(get_session),
) -> list[SEquipmentBasicResponse]:
    return await EquipmentService.get_basic_list(session)


@router.get("/list_full/", summary="Получить все оборудование")
async def get_all_full_equipments(
    session: AsyncSession = Depends(get_session),
) -> list[SEquipmentFullResponse]:
    return await EquipmentService.get_full_list(session)


@router.post(
    "/add/", status_code=status.HTTP_201_CREATED, summary="Добавить оборудование"
)
async def add_equipment(
    equipment: SEquipmentAdd, session: AsyncSession = Depends(get_session)
) -> SEquipmentFullResponse:
    return await EquipmentService.create_equipment(session, equipment)


@router.post(
    "/add_with_characteristic/",
    status_code=status.HTTP_201_CREATED,
    summary="Добавить оборудование вместе с характеристиками",
)
async def add_equipment_with_characteristic(
    data: SEquipmentWithCharacteristicAdd,
    session: AsyncSession = Depends(get_session),
) -> SEquipmentFullResponse:
    return await EquipmentService.create_equipment_with_characteristic(session, data)


@router.put("/update_put/", summary="Полное обновление оборудования")
async def update_put_equipment(
    data: SEquipmentPUT, session: AsyncSession = Depends(get_session)
) -> SEquipmentFullResponse:
    return await EquipmentService.update_equipment(session, data)


@router.put("/update_patch/", summary="Частичное обновление оборудования")
async def update_patch_equipment(
    data: SEquipmentPATCH, session: AsyncSession = Depends(get_session)
) -> SEquipmentFullResponse:
    return await EquipmentService.update_equipment(session, data)


@router.put(
    "/update_put_with_characteristic/",
    summary="Полное обновление оборудования вместе с характеристиками",
)
async def update_equipment_with_characteristic(
    data: SEquipmentWithCharacteristicUpdate,
    session: AsyncSession = Depends(get_session),
) -> SEquipmentFullResponse:
    return await EquipmentService.update_equipment_with_characteristic(session, data)
