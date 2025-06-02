from fastapi import APIRouter, Depends
from src.presale_block.tag2.dao import Tag2sDAO
from src.presale_block.tag2.schemas import STag2Add

router = APIRouter(prefix='/tag2', tags=['Работа с tag2'])

@router.post("/add/")
async def add_tag2(case: STag2Add) -> dict:
    check = await Tag2sDAO.add(**case.model_dump())
    if check:
        return {"message": f"Tag2 {check.pos_name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении tag2!"}