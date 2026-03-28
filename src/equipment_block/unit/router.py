from fastapi import APIRouter,Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.equipment_block.unit.service import UnitService
from src.equipment_block.unit.schemas import SUnitAdd, SUnitBasicResponse, SUnitPUT, SUnitPATCH
from src.users.dependencies import get_current_user

router = APIRouter(prefix="/unit", tags=["Работа с еденицами измерения"], dependencies=[Depends(get_current_user)])


@router.get("/list_basic/", summary="Получить все единицы измерения без связанных таблиц")
async def get_all_basic_unit(session: AsyncSession = Depends(get_session)) -> list[SUnitBasicResponse]:
    return await UnitService.get_basic_list(session)


@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить единицы измерения")
async def add_unit(data: SUnitAdd, session: AsyncSession = Depends(get_session)) -> SUnitBasicResponse:
    return await UnitService.create_unit(session, data)


@router.put("/update_PUT/", summary="Полное обновление единиц измерения")
async def update_put_unit(data: SUnitPUT, session: AsyncSession = Depends(get_session)) -> SUnitBasicResponse:
    return await UnitService.update_unit(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление единиц измерения")
async def update_patch_unit(data: SUnitPATCH, session: AsyncSession = Depends(get_session)) -> SUnitBasicResponse:
    return await UnitService.update_unit(session, data)
