from fastapi import APIRouter, Depends

from src.equipment_block.propertys.dao import PropertysDAO
from src.equipment_block.propertys.schemas import SPropertyAdd, SPropertyBasicResponse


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
async def add_company(property: SPropertyAdd) -> dict:
    check = await PropertysDAO.add(**property.model_dump())
    if check:
        return  {"message": F'Свойство "{check.short_name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении свойства!"}


#@router.put("/update/")
#async def update_presale(presale: SPreSaleUpdate) -> dict:
#    check = await PreSalesDAO.update(filter_by={'id': presale.id},
#                                   values={'presale_name':presale.presale_name, 'presale_description':presale.presale_description})
#    if check:
#        return {"message": "Описание расчет успешно обновлен!", "presale": presale}
#    else:
#        return {"message": "Ошибка при обновлении описания расчета!"}


#@router.delete("/delete/{major_id}")
#async def delete_major(major_id: int) -> dict:
#    check = await MajorsDAO.delete(id=major_id)
#    if check:
#        return {"message": f"Факультет с ID {major_id} удален!"}
#    else:
#        return {"message": "Ошибка при удалении факультета!"}
