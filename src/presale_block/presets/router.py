from fastapi import APIRouter
from src.presale_block.presets.dao import PreSetsDAO
from src.presale_block.presets.schemas import SPresetAdd, SPreSetBasicResponse, SPresetUpdate

router = APIRouter(prefix='/presets', tags=['Работа с пресетами'])

@router.post("/add/")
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

@router.put("/update/")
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