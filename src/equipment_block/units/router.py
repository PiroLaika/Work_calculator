from fastapi import APIRouter, Depends

from src.equipment_block.units.dao import UnitsDAO
from src.equipment_block.units.schemas import SUnitAdd, SUnitResponse


router = APIRouter(prefix='/unit', tags=['Работа с еденицами измерения'])

@router.get("/list/", summary="Получить все еденицы измерения")
async def get_all_units() -> list[SUnitResponse]:
    equipments = await UnitsDAO.find_all()
    return equipments

@router.post("/add/")
async def add_unit(unit: SUnitAdd) -> dict:
    check = await UnitsDAO.add(**unit.model_dump())
    if check:
        return  {"message": F'Еденица измерения "{check.short_name}" успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении еденицы измерения!"}