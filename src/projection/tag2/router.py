from fastapi import APIRouter, Depends
from src.projection.tag2.dao import Tag2sDAO
from src.projection.tag2.schemas import STag2Add

router = APIRouter(prefix='/tag2', tags=['Работа с tag2'])

@router.post("/add/")
async def add_case(case: STag2Add) -> dict:
    check = await Tag2sDAO.add(**case.model_dump())
    if check:
        return {f"message": "Tag2 {check.short_name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении tag2!"}
    