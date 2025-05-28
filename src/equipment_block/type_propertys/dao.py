from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.type_propertys.models import TypeProperty
from src.equipment_block.type_groups.schemas import STypeGroupBasicResponse


class TypePropertyDAO(BaseDAO):
    model = TypeProperty
