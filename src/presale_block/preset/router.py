from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.preset.service import PresetService, PresetEquipmentService
from src.users.dependencies import get_current_user
from src.presale_block.preset.schemas import (
    SPresetAdd,
    SPresetBasicResponse,
    SPresetPUT,
    SPresetPATCH,
    SPresetEquipmentAdd,
    SPresetEquipmentBasicReturn,
    SPresetEquipmentPUT,
    SPresetEquipmentPATCH,
)

router = APIRouter(prefix="/presets", tags=["Работа с пресетами"], dependencies=[Depends(get_current_user)])


@router.get("/list_basic/", summary="Получить все preset без связанных таблиц")
async def get_all_basic_preset(
    session: AsyncSession = Depends(get_session),
) -> list[SPresetBasicResponse]:
    return await PresetService.get_basic_list(session)


@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить preset")
async def add_preset(
    data: SPresetAdd, session: AsyncSession = Depends(get_session)
) -> SPresetBasicResponse:
    return await PresetService.create_preset(session, data)


@router.put("/update_PUT/", summary="Полное обновление preset")
async def update_put_preset(
    data: SPresetPUT, session: AsyncSession = Depends(get_session)
) -> SPresetBasicResponse:
    return await PresetService.update_preset(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление preset")
async def update_patch_preset(
    data: SPresetPATCH, session: AsyncSession = Depends(get_session)
) -> SPresetBasicResponse:
    return await PresetService.update_preset(session, data)




@router.post("/preset_equipment/add/", status_code=status.HTTP_201_CREATED, summary="Добавить в preset_equipment")
async def add_preset_equipment(
    data: SPresetEquipmentAdd, session: AsyncSession = Depends(get_session)
) -> SPresetEquipmentBasicReturn:
    return await PresetEquipmentService.create_preset_equipment(session, data)


@router.put("/preset_equipment/update_PUT/", summary="Полное обновление строки в preset_equipment")
async def update_put_preset_equipment(
    data: SPresetEquipmentPUT, session: AsyncSession = Depends(get_session)
) -> SPresetEquipmentBasicReturn:
    return await PresetEquipmentService.update_preset_equipment(session, data)


@router.put("/preset_equipment/update_PATCH/", summary="Частичное обновление строки в preset_equipment")
async def update_patch_preset_equipment(
    data: SPresetEquipmentPATCH, session: AsyncSession = Depends(get_session)
) -> SPresetEquipmentBasicReturn:
    return await PresetEquipmentService.update_preset_equipment(session, data)
