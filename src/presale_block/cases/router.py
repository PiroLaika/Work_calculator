from fastapi import APIRouter, Depends
from src.presale_block.cases.dao import CasesDAO
from src.presale_block.cases.schemas import SCaseAdd

router = APIRouter(prefix='/cases', tags=['Работа с шкафами'])

@router.post("/add/")
async def add_case(case: SCaseAdd) -> dict:
    check = await CasesDAO.add(**case.model_dump())
    if check:        
        return {"message": f"Шкаф {check.short_name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении шкафа!"}
    