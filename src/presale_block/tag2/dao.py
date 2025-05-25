from sqlalchemy import select
from sqlalchemy.orm import load_only, selectinload

from src.dao.base import BaseDAO
from src.database import async_session_maker
from src.presale_block.tag2.models import Tag2



class Tag2sDAO(BaseDAO):
    model = Tag2