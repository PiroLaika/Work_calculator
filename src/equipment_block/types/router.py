from fastapi import APIRouter, Depends

from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.types.schemas import STypeAdd, STypeFullResponse


router = APIRouter(prefix='/type', tags=['Работа с типами оборудования'])

@router.post("/add/")
async def add_unit(unit: STypeAdd) -> dict:
    check = await TypesDAO.add(**unit.model_dump())
    if check:
        return  {"message": F'Тип "{check.name}" успешно добавлен'}
    else:
        return {"message": "Ошибка при добавлении типа!"}
    
@router.get("/get/{type_id}/", summary="Получить полный тип товара по id")
async def get_one_full_type(type_id:int) :#-> STypeFullResponse | None
    presale = await TypesDAO.find_full_data(type_id=type_id)
    return presale
