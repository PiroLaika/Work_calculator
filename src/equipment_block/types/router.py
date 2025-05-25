from fastapi import APIRouter, Depends

from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.types.schemas import STypeAdd, STypeBasicResponse


router = APIRouter(prefix='/type', tags=['Работа с типами товаров'])

@router.get("/list/", summary="Получить все типы")
async def get_all_types() -> list[STypeBasicResponse]:
    equipments = await TypesDAO.find_all()
    return equipments

@router.post("/add/")
async def add_unit(unit: STypeAdd) -> dict:
    check = await TypesDAO.add(**unit.model_dump())
    if check:
        return  {"message": F'Тип "{check.name}" успешно добавлен'}
    else:
        return {"message": "Ошибка при добавлении типа!"}