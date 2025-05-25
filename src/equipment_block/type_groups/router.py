from fastapi import APIRouter, Depends

from src.equipment_block.type_groups.dao import TypeGroupsDAO
from src.equipment_block.type_groups.schemas import STypeGroupAdd, STypeGroupBasicResponse


router = APIRouter(prefix='/type_group', tags=['Работа с группами в которые входят типы оборудования'])

@router.get("/list/", summary="Получить все группы типов оборудования")
async def get_all_groups() -> list[STypeGroupBasicResponse]:
    groups = await TypeGroupsDAO.find_basic_type_groups()
    return groups

@router.post("/add/")
async def add_group(group: STypeGroupAdd) -> dict:
    check = await TypeGroupsDAO.add(**group.model_dump())
    if check:
        return  {"message": F'Группа "{check.name}" успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении группы!"}