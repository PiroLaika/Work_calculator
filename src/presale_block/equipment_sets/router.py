from fastapi import APIRouter, Depends
from src.presale_block.equipment_sets.dao import EquipmentSetDAO
from src.presale_block.equipment_sets.schemas import SEquipmentSetAdd

router = APIRouter(prefix="/eq_set", tags=["Работа с сборками оборудования"])


@router.post("/add/")
async def add_case(case: SEquipmentSetAdd) -> dict:
    check = await EquipmentSetDAO.add(**case.model_dump())
    if check:
        return {"message": f'Сборка оборудования {check.name} {check.pos_name} успешно добавлена!'}
    else:
        return {"message": "Ошибка при добавлении сборки!"}
