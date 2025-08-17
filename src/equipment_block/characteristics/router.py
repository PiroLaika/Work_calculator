from fastapi import APIRouter, Depends

from src.equipment_block.equipments.dao import EquipmentsDAO
from src.equipment_block.equipments.schemas import SEquipmentAdd, SEquipmentBasicResponse


router = APIRouter(prefix='/equipment', tags=['Работа с оборудованием'])

@router.post("/add/")
async def add_equipment(equipment: SEquipmentAdd) -> dict:
    check = await EquipmentsDAO.add(**equipment.model_dump())
    if check:
        return  {"message": F'Оборудование "{check.name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении оборудования!"}


