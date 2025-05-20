from fastapi import APIRouter, Depends
from src.projection.cases.dao import CasesDAO
from src.projection.cases.schemas import SCaseAdd, SCaseReturn

router = APIRouter(prefix='/cases', tags=['Работа с шкафами'])

@router.post("/add/")
async def add_case(case: SCaseAdd) -> SCaseReturn | dict:
    check = await CasesDAO.add(**case.model_dump())
    if check:
        return check
    else:
        return {"message": "Ошибка при добавлении шкафа!"}
    