from fastapi import APIRouter
from src.presale_block.presets.dao import PreSetsDAO
from src.presale_block.presets.schemas import SPresetAdd

router = APIRouter(prefix='/preset', tags=['Работа с пресетами'])

@router.post("/add/")
async def add_preset(preset: SPresetAdd) -> dict:
    check = await SPresetAdd.add(**preset.model_dump())
    if check:
        return {"message": f"Пресет {check.name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении пресета!"}
    