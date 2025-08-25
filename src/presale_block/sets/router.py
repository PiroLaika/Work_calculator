from fastapi import APIRouter, Depends
from src.presale_block.sets.dao import SetDAO
from src.presale_block.sets.schemas import SSetAdd, SSetUpdate

router = APIRouter(prefix="/set", tags=["Работа с сборками оборудования"])


@router.post("/add/")
async def add_set(set: SSetAdd) -> dict:
    check = await SetDAO.add(**set.model_dump())
    if check:
        return {"message": f'Сборка оборудования {check.name} {check.pos_name} успешно добавлена!'}
    else:
        return {"message": "Ошибка при добавлении сборки!"}

@router.put("/update/")
async def update_set(data: SSetUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await SetDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание сборки успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания сборки!"}