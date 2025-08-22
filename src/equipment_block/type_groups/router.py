from fastapi import APIRouter, Depends

from src.equipment_block.type_groups.dao import TypeGroupsDAO
from src.equipment_block.type_groups.schemas import STypeGroupAdd, STypeGroupBasicResponse, STypeGroupUpdate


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
    
@router.put("/update/")
async def update_group(data: STypeGroupUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await TypeGroupsDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание группы успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания группы!"}