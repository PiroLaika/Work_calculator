from fastapi import APIRouter, Depends
from src.presale_block.sets.dao import SetDAO, SetEquipmentDAO
from src.presale_block.sets.schemas import SSetAdd, SSetUpdate, SSetEquipmentAdd, SSetEquipmentUpdate

router = APIRouter(prefix="/set", tags=["Работа с сборками оборудования"])


@router.post("/add_set/")
async def add_set(set: SSetAdd) -> dict:
    check = await SetDAO.add(**set.model_dump())
    if check:
        return {"message": f'Сборка оборудования {check.name} {check.pos_name} успешно добавлена!'}
    else:
        return {"message": "Ошибка при добавлении сборки!"}

@router.put("/update_set/")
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
    


@router.post("/add_set_equipment/")
async def add_set_equipment(set_equipment: SSetEquipmentAdd) -> dict:
    check = await SetEquipmentDAO.add(set_equipment)
    if check:
        return {"message": f'Ооборудованияе в сборку успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в сборку!"}
    
@router.put("/update_set_equipment/")
async def update_set_equipment(data: SSetEquipmentUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await SetEquipmentDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание сбори оборудования успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания сбори оборудования!"}
