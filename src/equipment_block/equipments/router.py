from fastapi import APIRouter, Depends

from src.equipment_block.equipments.dao import EquipmentsDAO, CharacteristicsDAO
from src.equipment_block.equipments.schemas import SEquipmentAdd, SEquipmentBasicResponse, SCharacteristicAdd, SEquipmenUpdate


router = APIRouter(prefix='/equipment', tags=['Работа с оборудованием'])

@router.get("/list/", summary="Получить все оборудование без связанных таблиц")
async def get_all_basic_equipments() -> list[SEquipmentBasicResponse]:
    equipments = await EquipmentsDAO.find_basic_equipments()
    return equipments

@router.get("/list_full/", summary="Получить все оборудование")
async def get_all_basic_equipments():# -> list[SEquipmentBasicResponse]:
    equipments = await EquipmentsDAO.find_full_data()
    return equipments

# @router.get("/get/{presale_id}/", summary="Получить полный расчет по id")
# async def get_presale(presale_id:int) -> SPreSaleFullResponse | None:
#     presale = await PreSalesDAO.find_full_data(presale_id=presale_id)
#     return presale

@router.post("/add/")
async def add_equipment(equipment: SEquipmentAdd) -> dict:
    check = await EquipmentsDAO.add(**equipment.model_dump())
    if check:
        return  {"message": f'Оборудование "{check.name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении оборудования!"}


@router.put("/update/")
async def update_equipment(data: SEquipmenUpdate) -> dict:
    update_values = data.model_dump(
        exclude={'id'}, 
        exclude_none=True
    )
    
    if not update_values:
        return {"message": "Нет данных для обновления!"}
    
    check = await EquipmentsDAO.update(
        filter_by={'id': data.id},
        **update_values
    )

    if check:
        return {"message": "Описание оборудования успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания оборудования!"}


#@router.delete("/delete/{major_id}")
#async def delete_major(major_id: int) -> dict:
#    check = await MajorsDAO.delete(id=major_id)
#    if check:
#        return {"message": f"Факультет с ID {major_id} удален!"}
#    else:
#        return {"message": "Ошибка при удалении факультета!"}




@router.post("/characteristics/add/")
async def add_characteristics(characteristics: SCharacteristicAdd) -> dict:
    check = await CharacteristicsDAO.add(**characteristics.model_dump())
    if check:
        return  {"message": 'Характеристики успешно добавлены'}
    else:
        return {"message": "Ошибка при добавлении характеристик!"}

