from fastapi import APIRouter, Depends

from src.equipment_block.type_propertys.dao import TypePropertyDAO
from src.equipment_block.type_propertys.schemas import STypePropertyAdd, STypePropertyResponse


router = APIRouter(prefix='/type_property', tags=['Работа с связкой тип - свойство'])

@router.get("/list/", summary="Получить все связки тип - свойство")
async def get_all_type_propertys() -> list[STypePropertyResponse]:
    groups = await TypePropertyDAO.find_all()
    return groups

@router.post("/add/")
async def add_type_propertys(type_property: STypePropertyAdd) -> dict:
    check = await TypePropertyDAO.add(**type_property.model_dump())
    if check:
        return {"message": F'Связка тип - свойство успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении!"}
    