
from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.set_patterns.models import SetPattern, SetPatternType



class SetPatternDAO(BaseDAO):
    model = SetPattern


class SetPatternTypeDAO(BaseDAO):
    model = SetPatternType