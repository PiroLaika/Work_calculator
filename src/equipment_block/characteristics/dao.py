from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload, joinedload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.characteristics.models import Characteristic
from src.equipment_block.characteristics.schemas import SCharacteristicResponse


class CharacteristicsDAO(BaseDAO):
    model = Characteristic

