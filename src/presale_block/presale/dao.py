from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.presale.models import PreSale
from src.presale_block.presale.schemas import (
    SPresaleFullResponse,
    SPresaleWithRootAreaResponse,
    SPresaleWithCaseSetAndRootAreaResponse,
)
from src.presale_block.area.schemas import SAreaFullResponse

from src.presale_block.case.dao import CaseDAO
from src.presale_block.area.dao import AreaDAO
from src.presale_block.set.dao import SetDAO


class PresaleDAO(BaseDAO):
    model = PreSale

    @classmethod
    async def _get_presale_with_root_area(
        cls, session, presale_id: int
    ) -> SPresaleWithRootAreaResponse | None:
        query = (
            select(cls.model)
            .options(selectinload(cls.model.cases).selectinload(CaseDAO.model.areas))
            .filter(cls.model.id == presale_id)
        )

        result = await session.execute(query)
        result_presale = result.scalar_one_or_none()

        if not result_presale:
            return None
        # Приобразуем Presale в Pydantic модель
        result_presale_model = SPresaleWithRootAreaResponse.model_validate(
            result_presale, from_attributes=True
        )
        return result_presale_model
