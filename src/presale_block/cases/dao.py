from src.dao.base import BaseDAO
from src.presale_block.cases.models import Case


class CasesDAO(BaseDAO):
    model = Case