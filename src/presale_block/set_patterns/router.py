from fastapi import APIRouter, Depends
from src.presale_block.set_patterns.dao import SetPatternDAO
from src.presale_block.set_patterns.schemas import SSetPatternAdd, SSetPatternUpdate

router = APIRouter(prefix="/set_pattern", tags=["Работа с шаблонами сборок"])


@router.post("/add/")
async def add_pattern(set: SSetPatternAdd) -> dict:
    check = await SetPatternDAO.add(**set.model_dump())
    if check:
        return {"message": f'Шаблон сборки {check.name} успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении шаблона сборки!"}

@router.put("/update/")
async def update_pattern(data: SSetPatternUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await SetPatternDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание паттерна успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания паттерна!"}