from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.units.models import Unit



class UnitsDAO(BaseDAO):
    model = Unit
