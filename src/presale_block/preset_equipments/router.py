from fastapi import APIRouter, Depends
from src.presale_block.preset_equipments.dao import PresetEquipmentDAO
from src.presale_block.preset_equipments.schemas import SPresetEquipmentAdd

router = APIRouter(prefix="/preset_equipment", tags=["Работа с оборудованием для пресета"])


@router.post("/add/")
async def add_preset_equipment(preset_equipment: SPresetEquipmentAdd) -> dict:
    check = await PresetEquipmentDAO.add(**preset_equipment.model_dump())
    if check:
        return {"message": f'Ооборудованияе в пресет успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в пресет!"}
