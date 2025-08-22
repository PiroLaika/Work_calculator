from fastapi import APIRouter, Depends

from src.equipment_block.propertys.dao import PropertysDAO
from src.equipment_block.propertys.schemas import SPropertyAdd, SPropertyBasicResponse, SPropertyUpdate


router = APIRouter(prefix='/property', tags=['Работа с свойствами'])

@router.get("/list/", summary="Получить все свойства без связанных таблиц")
async def get_all_basic_propertys() -> list[SPropertyBasicResponse]:
    propertys = await PropertysDAO.find_basic_propertys()
    return propertys

# @router.get("/get/{presale_id}/", summary="Получить полный расчет по id")
# async def get_presale(presale_id:int) -> SPreSaleFullResponse | None:
#     presale = await PreSalesDAO.find_full_data(presale_id=presale_id)
#     return presale

@router.post("/add/")
async def add_property(property: SPropertyAdd) -> dict:
    check = await PropertysDAO.add(**property.model_dump())
    if check:
        return  {"message": f'Свойство "{check.name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении свойства!"}


@router.put("/update/")
async def update_property(data: SPropertyUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await PropertysDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание свойства успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания свойства!"}
