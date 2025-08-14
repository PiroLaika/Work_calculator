
from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.preset_equipments.models import PresetEquipment



class PresetEquipmentDAO(BaseDAO):
    model = PresetEquipment
