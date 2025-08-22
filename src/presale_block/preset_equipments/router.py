from fastapi import APIRouter, Depends
from src.presale_block.preset_equipments.dao import PresetEquipmentDAO
from src.presale_block.preset_equipments.schemas import SPresetEquipmentAdd, SPresetEquipmentUpdate

router = APIRouter(prefix="/preset_equipment", tags=["Работа с оборудованием для пресета"])


@router.post("/add/")
async def add_preset_equipment(preset_equipment: SPresetEquipmentAdd) -> dict:
    check = await PresetEquipmentDAO.add(**preset_equipment.model_dump())
    if check:
        return {"message": f'Ооборудованияе в пресет успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в пресет!"}

@router.put("/update/")
async def update_preset_equipment(data: SPresetEquipmentUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await PresetEquipmentDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание оборудования пресета успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания оборудования пресета!"}