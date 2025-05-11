from sqlalchemy import select
from sqlalchemy.orm import load_only
from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.projection.presales.models import PreSale


class PreSalesDAO(BaseDAO):
    model = PreSale

    @classmethod
    async def find_basic_presales(cls) -> list[PreSale]:
        async with async_session_maker() as session:
            result = await session.execute(
                select(PreSale).options(
                    load_only(
                        PreSale.id,
                        PreSale.name,
                        PreSale.description
                    )
                )
            )
            return result.scalars().all()