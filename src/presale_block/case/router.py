from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.presale_block.case.service import CaseService
from src.presale_block.case.schemas import SCaseAdd, SCasePUT, SCasePATCH, SCaseBasicResponse
from src.users.dependencies import get_current_user

router = APIRouter(prefix="/cases", tags=['Работа с шкафами'], dependencies=[Depends(get_current_user)])

@router.get("/get_basic/{presale_id}/", summary="Получить шкаф по id без связанных таблиц")
async def get_case(case_id:int, session: AsyncSession = Depends(get_session)) -> SCaseBasicResponse | None:
    return await CaseService.get_by_id(session, case_id)

@router.post("/add/", status_code=status.HTTP_201_CREATED, summary="Добавить шкаф")
async def add_case(
    data: SCaseAdd, session: AsyncSession = Depends(get_session)
) -> SCaseBasicResponse:
    return await CaseService.create_case(session, data)


@router.put("/update_PUT/", summary="Полное обновление шкафа")
async def update_put_case(
    data: SCasePUT, session: AsyncSession = Depends(get_session)
) -> SCaseBasicResponse:
    return await CaseService.update_case(session, data)


@router.put("/update_PATCH/", summary="Частичное обновление шкафа")
async def update_patch_case(
    data: SCasePATCH, session: AsyncSession = Depends(get_session)
) -> SCaseBasicResponse:
    return await CaseService.update_case(session, data)
