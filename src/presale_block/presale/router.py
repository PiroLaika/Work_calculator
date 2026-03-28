from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.presale.service import PresaleService
from src.presale_block.presale.schemas import SPresaleAdd, SPresalePUT, SPresalePATCH, SPresaleFullResponse, SPresaleBasicResponse
from src.users.dependencies import get_current_user

router = APIRouter(prefix='/presales', tags=['Работа с расчетами'], dependencies=[Depends(get_current_user)])

@router.get("/list_basic/", summary="Получить все расчеты без связанных таблиц")
async def get_all_basic_presales(session: AsyncSession = Depends(get_session)) -> list[SPresaleBasicResponse]:
    return await PresaleService.get_basic_list(session)


@router.get("/get_full/{presale_id}/", summary="Получить полный расчет по id")
async def get_presale(presale_id:int, session: AsyncSession = Depends(get_session)) -> SPresaleFullResponse | None:
    return await PresaleService.get_full_presale_by_id(session, presale_id)


@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить расчет")
async def add_presale(
    data: SPresaleAdd, session: AsyncSession = Depends(get_session)
) -> SPresaleBasicResponse:
    return await PresaleService.create_presale(session, data)


@router.put("/update_PUT/", summary="Полное обновление расчета")
async def update_put_presale(
    data: SPresalePUT, session: AsyncSession = Depends(get_session)
) -> SPresaleBasicResponse:
    return await PresaleService.update_presale(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление расчета")
async def update_patch_presale(
    data: SPresalePATCH, session: AsyncSession = Depends(get_session)
) -> SPresaleBasicResponse:
    return await PresaleService.update_presale(session, data)

