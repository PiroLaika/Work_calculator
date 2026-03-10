"""
from fastapi import APIRouter, status
from src.presale_block.pattern_type.dao import PatternTypeDAO
from src.presale_block.pattern_type.schemas import SPatternTypeAdd, SPatternTypeUpdate

router = APIRouter(prefix="/pattern_types", tags=["Работа с типами входящим в паттерн сборки"])


@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_pattern_type(pattern_type: SPatternTypeAdd) -> dict:
    check = await PatternTypeDAO.add(**pattern_type.model_dump())
    if check:
        return {"message": f'Тип в паттерн успешно добавлен!'}
    else:
        return {"message": "Ошибка при добавлении типа в паттерн!"}

@router.put("/update/")
async def update_pattern_type(data: SPatternTypeUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await PatternTypeDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Тип в паттерне успешно обновлен!", "data": data}
    else:
        return {"message": "Ошибка при обновлении типа в паттерне!"}
        """