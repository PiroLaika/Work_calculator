from fastapi import APIRouter, Depends
from src.presale_block.areas.dao import AreasDAO
from src.presale_block.areas.schemas import SAreaInAreaAdd, SAreaInCaseAdd

router = APIRouter(prefix='/area', tags=['Работа с зонами'])

@router.get("/get/{area_id}/", summary="Получить зоны по id")
async def get_area(area_id: int) :#-> SPreSaleFullResponse | None:
    area = await AreasDAO.get_area_with_all_childrens(area_id) 
    return area

@router.post("/add_in_case/")
async def add_area_in_case(data: SAreaInCaseAdd) -> dict:
    check = await AreasDAO.add(None, **data.model_dump())
    if check:
        return {"message": f"Зона {check.name} успешно добавлена!"}
    else:
        return {"message": "Ошибка при добавлении зоны!"}
    
@router.post("/add_in_area/")
async def add_area_in_area(data: SAreaInAreaAdd) -> dict:
    check = await AreasDAO.add(**data.model_dump())
    if check:
        return {"message": f"Зона {check.name} успешно добавлена!"}
    else:
        return {"message": "Ошибка при добавлении зоны!"}