from fastapi import APIRouter, Depends
from src.projection.presales.dao import PreSalesDAO
from src.projection.presales.schemas import SPreSale, SPreSaleAdd, SPreSaleUpdate, SPreSaleByFilter

router = APIRouter(prefix='/presales', tags=['Работа с расчетами'])

@router.get("/by_filter", summary="Получить счета по фильтру")
async def get_presales_by_filter(request_body: SPreSaleByFilter = Depends()) -> list[SPreSale]:
    print(request_body)
    rez = await PreSalesDAO.find_all(**request_body.model_dump())
    return rez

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
