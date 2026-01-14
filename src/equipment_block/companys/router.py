from fastapi import APIRouter, status

from src.equipment_block.companys.dao import CompanysDAO
from src.equipment_block.companys.schemas import SCompanyAdd, SCompanyBasicResponse, SCompanyUpdate


router = APIRouter(prefix='/company', tags=['Работа с компаниями'])

@router.get("/list/", summary="Получить все компании без связанных таблиц")
async def get_all_basic_companys() -> list[SCompanyBasicResponse]:
    equipments = await CompanysDAO.find_basic_companys()
    return equipments

# @router.get("/get/{presale_id}/", summary="Получить полный расчет по id")
# async def get_presale(presale_id:int) -> SPreSaleFullResponse | None:
#     presale = await PreSalesDAO.find_full_data(presale_id=presale_id)
#     return presale

@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_company(company: SCompanyAdd) -> dict:
    check = await CompanysDAO.add(**company.model_dump())
    if check:
        return  {"message": F'Компания "{check.short_name}" успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении компании!"}


@router.put("/update/")
async def update_company(data: SCompanyUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await CompanysDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание компании успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания компании!"}


@router.delete("/delete/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(company_id: int) -> dict:
    check = await CompanysDAO.delete(id=company_id)
    if check:
        return
    else:
        return {"message": "Ошибка при удалении!"}
