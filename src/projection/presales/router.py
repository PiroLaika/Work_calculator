from fastapi import APIRouter, Depends

from src.projection.presales.dao import PreSalesDAO
from src.projection.presales.schemas import SPreSaleAdd, SPreSaleUpdate, SPreSaleFilter, SPreSaleResponse


router = APIRouter(prefix='/presales', tags=['Работа с расчетами'])

@router.get("/basic/", summary="Получить все расчеты без связанных таблиц")
async def get_all_presales() -> list[SPreSaleResponse]:
    presales = await PreSalesDAO.find_basic_presales()
    return presales

@router.post("/add/")
async def add_presale(presale: SPreSaleAdd) -> dict:
    check = await PreSalesDAO.add(**presale.model_dump())
    if check:
        return {"message": "Расчет успешно добавлен!", "presale": presale}
    else:
        return {"message": "Ошибка при добавлении расчета!"}


@router.put("/update/")
async def update_presale(presale: SPreSaleUpdate) -> dict:
    check = await PreSalesDAO.update(filter_by={'id': presale.id},
                                   values={'presale_name':presale.presale_name, 'presale_description':presale.presale_description})
    if check:
        return {"message": "Описание расчет успешно обновлен!", "presale": presale}
    else:
        return {"message": "Ошибка при обновлении описания расчета!"}


#@router.delete("/delete/{major_id}")
#async def delete_major(major_id: int) -> dict:
#    check = await MajorsDAO.delete(id=major_id)
#    if check:
#        return {"message": f"Факультет с ID {major_id} удален!"}
#    else:
#        return {"message": "Ошибка при удалении факультета!"}
