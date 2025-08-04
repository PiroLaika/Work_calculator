from fastapi import APIRouter, Depends
from src.presale_block.set_patterns.dao import SetPatternDAO
from src.presale_block.set_patterns.schemas import SSetPatternAdd

router = APIRouter(prefix="/set_pattern", tags=["Работа с шаблонами сборок"])


@router.post("/add/")
async def add_set(set: SSetPatternAdd) -> dict:
    check = await SetPatternDAO.add(**set.model_dump())
    if check:
        return {"message": f'Шаблон сборки {check.name} успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении шаблона сборки!"}
