from fastapi import APIRouter, Depends

from src.equipment_block.types.dao import TypesDAO
from src.equipment_block.types.schemas import STypeAdd, STypeFullResponse, STypeUpdate


router = APIRouter(prefix='/type', tags=['Работа с типами оборудования'])

@router.post("/add/")
async def add_type(type: STypeAdd) -> dict:
    check = await TypesDAO.add(**type.model_dump())
    if check:
        return  {"message": F'Тип "{check.name}" успешно добавлен'}
    else:
        return {"message": "Ошибка при добавлении типа!"}
    
@router.get("/get/{type_id}/", summary="Получить полный тип товара по id")
async def get_one_full_type(type_id:int) -> STypeFullResponse | None:
    presale = await TypesDAO.find_full_data(type_id=type_id)
    return presale

@router.put("/update/")
async def update_type(data: STypeUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await TypesDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание типа успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания типа!"}