from fastapi import APIRouter, Depends
from src.projection.tag1.dao import Tag1sDAO
from src.projection.tag1.schemas import STag1Add, STag1Return

router = APIRouter(prefix='/tag1', tags=['Работа с tag1'])

@router.post("/add/")
async def add_case(case: STag1Add) -> STag1Return | dict:
    check = await Tag1sDAO.add(**case.model_dump())
    if check:
        return check
    else:
        return {"message": "Ошибка при добавлении tag1!"}
    