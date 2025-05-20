from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.projection.tag1.models import Tag1
from src.projection.presales.schemas import SPreSaleBasicResponse, SPreSaleFullResponse
from src.projection.cases.models import Case


class Tag1sDAO(BaseDAO):
    model = Tag1
