from fastapi import APIRouter, status, HTTPException

from src.equipment_block.types.dao import TypesDAO, TypeGroupsDAO, TypePropertyDAO, PropertysDAO
from src.equipment_block.types.schemas import STypeAdd, STypeFullResponse, STypeUpdate, STypeGroupBasicResponse, STypeGroupFullResponse, STypeGroupAdd, STypeGroupUpdate, STypePropertyResponse, STypePropertyAdd, SPropertyBasicResponse, SPropertyAdd, SPropertyUpdate


router = APIRouter(prefix='/type', tags=['Работа с типами оборудования'])

@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_type(type: STypeAdd) -> dict:
    check = await TypesDAO.add(**type.model_dump())
    if check:
        return  {"message": F'Тип "{check.name}" успешно добавлен'}
    else:
        return {"message": "Ошибка при добавлении типа!"}
    
@router.get("/get/{type_id}/", summary="Получить полный тип оборудования по id")
async def get_one_full_type(type_id:int) -> STypeFullResponse | None:
    presale = await TypesDAO.find_full_data(type_id=type_id)
    if presale:
        return presale
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID не найден"
        )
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
    
@router.delete("/delete/{type_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_type(type_id: int) -> dict:
    check = await TypesDAO.delete(id=type_id)
    if check:
       return
    else:
        return {"message": "Ошибка при удалении!"}

@router.get("/group/list/", summary="Получить все группы типов оборудования")
async def get_all_groups() -> list[STypeGroupBasicResponse]:
    groups = await TypeGroupsDAO.find_basic_type_groups()
    return groups

@router.get("/group/list_full/", summary="Получить все группы c типами оборудования")
async def get_full_groups() -> list[STypeGroupFullResponse]:
    groups = await TypeGroupsDAO.find_full_type_groups()
    return groups

@router.post("/group/add/", status_code=status.HTTP_201_CREATED)
async def add_group(group: STypeGroupAdd) -> STypeGroupBasicResponse | dict:
    check = await TypeGroupsDAO.add(**group.model_dump())
    if check:
        return check
    else:
        return {"message": "Ошибка при добавлении группы!"}
    
@router.put("/group/update/")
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
    
@router.delete("/group/delete/{group_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_group(group_id: int) -> dict:
    check = await TypeGroupsDAO.delete(id=group_id)
    if check:
        return
    else:
        return {"message": "Ошибка при удалении!"}


@router.get("/type_property/list/", summary="Получить все связки тип - свойство")
async def get_all_type_propertys() -> list[STypePropertyResponse]:
    groups = await TypePropertyDAO.find_all()
    return groups

@router.post("/type_property/add/", status_code=status.HTTP_201_CREATED)
async def add_type_propertys(type_property: STypePropertyAdd) -> dict:
    check = await TypePropertyDAO.add(**type_property.model_dump())
    if check:
        return {"message": F'Связка тип - свойство успешно добавлена'}
    else:
        return {"message": "Ошибка при добавлении!"}
    
@router.delete("/type_property/delete/{type_property_id}")
async def delete_type_property(type_property_id: int) -> dict:
    check = await TypePropertyDAO.delete(id=type_property_id)
    if check:
       return {"message": f"Свойство типа с ID {type_property_id} удалено!"}
    else:
        return {"message": "Ошибка при удалении!"}
    
@router.get("/property/list/", summary="Получить все свойства без связанных таблиц")
async def get_all_basic_propertys() -> list[SPropertyBasicResponse]:
    propertys = await PropertysDAO.find_basic_propertys()
    return propertys

@router.post("/property/add/", status_code=status.HTTP_201_CREATED)
async def add_property(property: SPropertyAdd) -> dict:
    check = await PropertysDAO.add(**property.model_dump())
    if check:
        return  {"message": f'Свойство "{check.name}" успешно добавлено'}
    else:
        return {"message": "Ошибка при добавлении свойства!"}


@router.put("/property/update/")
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
    
@router.delete("/property/delete/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_property(property_id: int) -> dict:
    check = await PropertysDAO.delete(id=property_id)
    if check:
       return 
    else:
        return {"message": "Ошибка при удалении!"}