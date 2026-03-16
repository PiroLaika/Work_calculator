from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.equipment_block.company.models import Company
from src.equipment_block.company.schemas import SCompanyBasicResponse


class CompanyDAO(BaseDAO):
    model = Company
