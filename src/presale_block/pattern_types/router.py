from fastapi import APIRouter, Depends
from src.presale_block.pattern_types.dao import PatternTypeDAO
from src.presale_block.pattern_types.schemas import SPatternTypeAdd

router = APIRouter(prefix="/pattern_types", tags=["Работа с типами входящим в паттерн сборки"])


@router.post("/add/")
async def add_pattern_type(pattern_type: SPatternTypeAdd) -> dict:
    check = await PatternTypeDAO.add(**pattern_type.model_dump())
    if check:
        return {"message": f'Тип в паттерн успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении типа в паттерн!"}
