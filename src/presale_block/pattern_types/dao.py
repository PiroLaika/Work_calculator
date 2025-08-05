
from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.pattern_types.models import PatternType



class PatternTypeDAO(BaseDAO):
    model = PatternType
