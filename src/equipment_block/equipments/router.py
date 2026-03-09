from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.dependencies import get_session
from src.equipment_block.equipments.service import EquipmentService
from src.equipment_block.equipments.schemas import (
    SEquipmentAdd,
    SEquipmentBasicResponse,
    SEquipmentFullResponse,
    SCharacteristicAdd,
    SEquipmenUpdate,
    SEquipmentWithCharacteristicAdd,
    SEquipmentWithCharacteristicUpdate,
)
from src.equipment_block.equipments.dao import EquipmentDAO

router = APIRouter(prefix="/equipment", tags=["Работа с оборудованием"])


@router.get("/list/", summary="Получить все оборудование без связанных таблиц")
async def get_all_basic_equipments(session: AsyncSession = Depends(get_session)) -> list[SEquipmentBasicResponse]:
    equipment = await EquipmentService.get_basic_list(session)
    return equipment


@router.get("/list_full/", summary="Получить все оборудование")
async def get_all_full_equipments(session: AsyncSession = Depends(get_session)) -> list[SEquipmentFullResponse]:
    equipment = await EquipmentService.get_full_list(session)
    return equipment


@router.get("/list_full_by_filter/", summary="Получить все оборудование по фильтру")
async def get_all_basic_equipments(
    art: str | None = None,
    name: str | None = None,
    company_id: int | None = None,
    unit_id: int | None = None,
    type_id: int | None = None,
    session: AsyncSession = Depends(get_session)
) -> list[SEquipmentFullResponse]:

    filter_by = {}
    if art:
        filter_by["art"] = art
    if name:
        filter_by["name"] = name
    if company_id:
        filter_by["company_id"] = company_id
    if unit_id:
        filter_by["unit_id"] = unit_id
    if type_id:
        filter_by["type_id"] = type_id

    equipment = await EquipmentService.get_full_list_by_filter(session, **filter_by)
    return equipment

"""
@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_equipment(equipment: SEquipmentAdd) -> dict:
    check = await EquipmentDAO.add(**equipment.model_dump())
    if check:
        return {"message": f'Оборудование "{check.name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении оборудования!"}


@router.post("/add_with_characteristic/", status_code=status.HTTP_201_CREATED)
async def add_equipment_with_characteristic(
    equipment_with_characteristic: SEquipmentWithCharacteristicAdd,
) -> dict:
    equipment = equipment_with_characteristic.model_dump(
        include=set(SEquipmentAdd.model_fields)
    )

    characteristic = None
    if equipment_with_characteristic.characteristic:
        characteristic = equipment_with_characteristic.characteristic.model_dump()

    check = await EquipmentDAO.add_equipments_with_characteristic(
        equipment, characteristic
    )
    if check:
        return {"message": f"Оборудование успешно добавлено"}
    else:
        return {"message": "Ошибка при добавлении оборудования!"}


@router.put("/update/")
async def update_equipment(data: SEquipmenUpdate) -> dict:
    update_values = data.model_dump(exclude={"id"}, exclude_none=True)

    if not update_values:
        return {"message": "Нет данных для обновления!"}

    check = await EquipmentDAO.update(filter_by={"id": data.id}, **update_values)

    if check:
        return {"message": "Описание оборудования успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания оборудования!"}


@router.put("/update_with_characteristic/")
async def update_equipment_with_characteristic(
    data: SEquipmentWithCharacteristicUpdate
) -> dict:

    update_values = data.model_dump(exclude={"id", "characteristic"}, exclude_none=True)

    if not update_values:
        return {"message": "Нет данных для обновления!"}

    check = await EquipmentDAO.update_equipments_with_characteristic(
        filter_by={"id": data.id}, characteristic=data.characteristic, **update_values
    )

    if check:
        return {"message": "Описание оборудования успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания оборудования!"}


@router.delete("/delete/{equipment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_equipment(equipment_id: int) -> None:
    check = await EquipmentDAO.delete(id=equipment_id)
    if check:
        return
    else:
        return 

"""