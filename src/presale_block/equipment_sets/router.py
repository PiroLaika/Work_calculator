from fastapi import APIRouter, Depends
from src.presale_block.sets.dao import SetDAO
from src.presale_block.sets.schemas import SSetAdd

router = APIRouter(prefix="/set", tags=["Работа с сборками оборудования"])


@router.post("/add/")
async def add_case(case: SSetAdd) -> dict:
    check = await SetDAO.add(**case.model_dump())
    if check:
        return {"message": f'Сборка оборудования {check.name} {check.pos_name} успешно добавлена!'}
    else:
        return {"message": "Ошибка при добавлении сборки!"}
