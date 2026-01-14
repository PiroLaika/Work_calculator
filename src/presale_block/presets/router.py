from fastapi import APIRouter, status
from src.presale_block.presets.dao import PreSetsDAO, PresetEquipmentDAO
from src.presale_block.presets.schemas import SPresetAdd, SPreSetBasicResponse, SPresetUpdate, SPresetEquipmentAdd, SPresetEquipmentReturn, SPresetEquipmentUpdate

router = APIRouter(prefix='/presets', tags=['Работа с пресетами'])

@router.post("/add_preset/")
async def add_preset(preset: SPresetAdd) -> dict:
    check = await PreSetsDAO.add(**preset.model_dump())
    if check:
        return {"message": f"Пресет {check.name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении пресета!"}
    
@router.get("/list/", summary="Получить все шаблоны без связанных таблиц")
async def get_all_basic_presets() -> list[SPreSetBasicResponse]:
    presets = await PreSetsDAO.find_basic_presets()
    return presets

@router.put("/update_preset/")
async def update_preset(data: SPresetUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await PreSetsDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание пресета успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания пресета!"}



@router.post("/add_preset_equipment/", status_code=status.HTTP_201_CREATED)
async def add_preset_equipment(preset_equipment: SPresetEquipmentAdd) -> dict:
    check = await PresetEquipmentDAO.add(**preset_equipment.model_dump())
    if check:
        return {"message": f'Оборудование в пресет успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в пресет!"}

@router.put("/update_preset_equipment/")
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