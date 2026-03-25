from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.set.service import SetService, SetEquipmentService
from src.presale_block.set.schemas import SSetInCaseAdd, SSetInAreaAdd, SSetPUT, SSetPATCH, SSetBasicResponse, SSetEquipmentAdd, SSetEquipmentUpdate

router = APIRouter(prefix="/set", tags=["Работа с сборками оборудования"])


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
    


@router.post("/add_set_equipment/", status_code=status.HTTP_201_CREATED)
async def add_set_equipment(set_equipment: SSetEquipmentAdd) -> dict:
    check = await SetEquipmentService.add(set_equipment)
    if check:
        return {"message": f'Ооборудованияе в сборку успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в сборку!"}
    
@router.put("/update_set_equipment/")
async def update_set_equipment(data: SSetEquipmentUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await SetEquipmentService.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание сбори оборудования успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания сбори оборудования!"}
