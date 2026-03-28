from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.area.service import AreaService
from src.presale_block.area.schemas import SAreaInAreaAdd, SAreaInCaseAdd, SAreaBasicResponse, SAreaPUT, SAreaPATCH
from src.users.dependencies import get_current_user


router = APIRouter(prefix='/area', tags=['Работа с зонами'], dependencies=[Depends(get_current_user)])

@router.get("/get_basic/{area_id}/", summary="Получить зону по id без связанных таблиц")
async def get_area(area_id:int, session: AsyncSession = Depends(get_session)) -> SAreaBasicResponse | None:
    return await AreaService.get_by_id(session, area_id)

@router.post("/add_in_case/", status_code=status.HTTP_201_CREATED, summary="Добавить зону в шкаф")
async def add_area_in_case(
    data: SAreaInCaseAdd, session: AsyncSession = Depends(get_session)
) -> SAreaBasicResponse:
    return await AreaService.create_area(session, data)

@router.post("/add_in_area/", status_code=status.HTTP_201_CREATED, summary="Добавить зону в другую зону")
async def add_area_in_area(
    data: SAreaInAreaAdd, session: AsyncSession = Depends(get_session)
) -> SAreaBasicResponse:
    return await AreaService.create_area(session, data)

@router.put("/update_PUT/", summary="Полное обновление зоны")
async def update_put_area(
    data: SAreaPUT, session: AsyncSession = Depends(get_session)
) -> SAreaBasicResponse:
    return await AreaService.update_area(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление зоны")
async def update_patch_area(
    data: SAreaPATCH, session: AsyncSession = Depends(get_session)
) -> SAreaBasicResponse:
    return await AreaService.update_area(session, data)
