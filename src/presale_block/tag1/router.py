from fastapi import APIRouter, Depends
from src.presale_block.tag1.dao import Tag1sDAO
from src.presale_block.tag1.schemas import STag1Add

router = APIRouter(prefix='/tag1', tags=['Работа с tag1'])

@router.post("/add/")
async def add_tag1(case: STag1Add) -> dict:
    check = await Tag1sDAO.add(**case.model_dump())
    if check:
        return {"message": f"Tag1 {check.short_name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении tag1!"}
    