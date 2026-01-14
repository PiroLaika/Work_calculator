from fastapi import APIRouter, status

from src.equipment_block.units.dao import UnitsDAO
from src.equipment_block.units.schemas import SUnitAdd, SUnitResponse, SUnitUpdate


router = APIRouter(prefix='/unit', tags=['Работа с еденицами измерения'])

@router.get("/list/", summary="Получить все еденицы измерения")
async def get_all_units() -> list[SUnitResponse]:
    equipments = await UnitsDAO.find_all()
    return equipments

@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_unit(unit: SUnitAdd) -> dict:
    check = await UnitsDAO.add(**unit.model_dump())
    if check:
        return  {"message": F'Еденица измерения "{check.short_name}" успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении еденицы измерения!"}
    
@router.put("/update/")
async def update_unit(data: SUnitUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await UnitsDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание ед. измерения успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания ед. измерения!"}
    
@router.delete("/delete/{unit_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_major(unit_id: int) -> dict:
    check = await UnitsDAO.delete(id=unit_id)
    if check:
        return
    else:
        return {"message": "Ошибка при удалении!"}