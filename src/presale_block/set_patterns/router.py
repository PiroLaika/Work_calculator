from fastapi import APIRouter, status
from src.presale_block.set_patterns.dao import SetPatternDAO, SetPatternTypeDAO
from src.presale_block.set_patterns.schemas import SSetPatternAdd, SSetPatternUpdate, SSetPatternTypeAdd, SSetPatternTypeReturn, SSetPatternTypeUpdate

router = APIRouter(prefix="/set_pattern", tags=["Работа с шаблонами сборок"])


@router.post("/add_pattern/", status_code=status.HTTP_201_CREATED)
async def add_pattern(set: SSetPatternAdd) -> dict:
    check = await SetPatternDAO.add(**set.model_dump())
    if check:
        return {"message": f'Шаблон сборки {check.name} успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении шаблона сборки!"}

@router.put("/update_pattern/")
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
    


@router.post("/add_type/", status_code=status.HTTP_201_CREATED)
async def add_pattern_type(pattern_type: SSetPatternTypeAdd) -> dict:
    check = await SetPatternTypeDAO.add(**pattern_type.model_dump())
    if check:
        return {"message": f'Тип в паттерн успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении типа в паттерн!"}

@router.put("/update_type/")
async def update_pattern_type(data: SSetPatternTypeUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await SetPatternTypeDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Тип в паттерне успешно обновлен!", "data": data}
    else:
        return {"message": "Ошибка при обновлении типа в паттерне!"}