from fastapi import APIRouter, Depends
from src.presale_block.set_equipments.dao import SetEquipmentDAO
from src.presale_block.set_equipments.schemas import SSetEquipmentAdd, SSetEquipmentUpdate

router = APIRouter(prefix="/set_equipment", tags=["Работа с оборудованием входящим в сборку"])


@router.post("/add/")
async def add_set_equipment(set_equipment: SSetEquipmentAdd) -> dict:
    check = await SetEquipmentDAO.add(set_equipment)
    if check:
        return {"message": f'Ооборудованияе в сборку успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в сборку!"}
    
@router.put("/update/")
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
