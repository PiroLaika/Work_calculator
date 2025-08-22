from fastapi import APIRouter, Depends

from src.presale_block.presales.dao import PreSalesDAO
from src.presale_block.presales.schemas import SPreSaleAdd, SPreSaleUpdate, SPreSaleFullResponse, SPreSaleBasicResponse


router = APIRouter(prefix='/presales', tags=['Работа с расчетами'])

@router.get("/list/", summary="Получить все расчеты без связанных таблиц")
async def get_all_basic_presales() -> list[SPreSaleBasicResponse]:
    presales = await PreSalesDAO.find_basic_presales()
    return presales

@router.get("/get/{presale_id}/", summary="Получить полный расчет по id")
async def get_presale(presale_id:int) :#-> SPreSaleFullResponse | None:
    presale = await PreSalesDAO.find_full_data(presale_id=presale_id) 
    return presale

@router.post("/add/")
async def add_presale(presale: SPreSaleAdd) -> dict:
    check = await PreSalesDAO.add(**presale.model_dump())
    if check:
        return  {"message": F'Расчет "{check.name}" успешно добавлен'}
    else:
        return {"message": "Ошибка при добавлении расчета!"}


@router.put("/update/")
async def update_presale(data: SPreSaleUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await PreSalesDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание расчета успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания расчета!"}


#@router.delete("/delete/{major_id}")
#async def delete_major(major_id: int) -> dict:
#    check = await MajorsDAO.delete(id=major_id)
#    if check:
#        return {"message": f"Факультет с ID {major_id} удален!"}
#    else:
#        return {"message": "Ошибка при удалении факультета!"}
