from fastapi import APIRouter, status
from src.presale_block.cases.dao import CasesDAO
from src.presale_block.cases.schemas import SCaseAdd, SCaseUpdate

router = APIRouter(prefix="/cases", tags=['Работа с "Перечнем шкафов"'])


@router.post("/add/", status_code=status.HTTP_201_CREATED)
async def add_case(case: SCaseAdd) -> dict:
    check = await CasesDAO.add(**case.model_dump())
    if check:
        return {"message": f"Шкаф {check.short_name} успешно добавлен!"}
    else:
        return {"message": "Ошибка при добавлении шкафа!"}


@router.put("/update/")
async def update_case(data: SCaseUpdate) -> dict:
    update_values = data.model_dump(exclude={"id"}, exclude_none=True)

    if not update_values:
        return {"message": "Нет данных для обновления!"}

    check = await CasesDAO.update(filter_by={"id": data.id}, **update_values)

    if check:
        return {"message": "Описание шкафа успешно обновлено!", "data": data}
    else:
        return {"message": "Ошибка при обновлении описания шкафа!"}
