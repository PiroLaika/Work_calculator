from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.unit.models import Unit



class UnitDAO(BaseDAO):
    model = Unit
