from fastapi import APIRouter, Depends
from src.projection.cases.dao import CasesDAO
from src.projection.cases.schemas import SCase, SCaseAdd

router = APIRouter(prefix='/cases', tags=['Работа с шкафами'])

@router.get("/by_filter", summary="Получить шкафы по фильтру")
async def get_cases_by_filter(request_body: SCase = Depends()) -> list[SCase]:
    rez = await CasesDAO.find_all(**request_body.model_dump())
    if rez is None:
        return {'message': f'Шкаф с указанными параметрами не найден!'}
    return rez

@router.post("/add/")
async def add_case(case: SCaseAdd) -> dict:
    check = await CasesDAO.add(**case.model_dump())
    if check:
        return {"message": "Шкаф успешно добавлен!", "case": case}
    else:
        return {"message": "Ошибка при добавлении шкафа!"}
    
#@router.delete("/delete/{major_id}")
#async def delete_major(major_id: int) -> dict:
#    check = await MajorsDAO.delete(id=major_id)
#    if check:
#        return {"message": f"Факультет с ID {major_id} удален!"}
#    else:
#        return {"message": "Ошибка при удалении факультета!"}
