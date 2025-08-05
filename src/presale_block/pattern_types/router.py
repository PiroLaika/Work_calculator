from fastapi import APIRouter, Depends
from src.presale_block.pattern_types.dao import PatternTypeDAO
from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.types.schemas import STypeAdd

router = APIRouter(prefix="/set_equipment", tags=["Работа с оборудованием входящим в сборку"])


@router.post("/add/")
async def add_set_equipment(set_equipment: STypeAdd) -> dict:
    check = await TypesDAO.add(**set_equipment.model_dump())
    if check:
        return {"message": f'Ооборудованияе в сборку успешно добавлено!'}
    else:
        return {"message": "Ошибка при добавлении оборудования в сборку!"}
