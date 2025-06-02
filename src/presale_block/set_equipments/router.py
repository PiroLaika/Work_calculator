from fastapi import APIRouter, Depends
from src.presale_block.set_equipments.dao import SetEquipmentDAO
from src.presale_block.set_equipments.schemas import SSetEquipmentAdd

router = APIRouter(prefix="/set_equipment", tags=["Работа с оборудованием входящим в сборку"])


@router.post("/add/")
async def add_set_equipment(set_equipment: SSetEquipmentAdd) -> dict:
    check = await SetEquipmentDAO.add(**set_equipment.model_dump())
    if check:
        return {"message": f'Ооборудованияе в сборку успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в сборку!"}
