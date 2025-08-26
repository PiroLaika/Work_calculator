from fastapi import APIRouter, Depends
from src.presale_block.areas.dao import AreasDAO
from src.presale_block.areas.schemas import SAreaAdd

router = APIRouter(prefix='/area', tags=['Работа с зонами'])

@router.post("/add/")
async def add_area(data: SAreaAdd) -> dict:
    check = await AreasDAO.add(**data.model_dump())
    if check:
        return {"message": f"Зона {check.name} успешно добавлена!"}
    else:
        return {"message": "Ошибка при добавлении зоны!"}
    