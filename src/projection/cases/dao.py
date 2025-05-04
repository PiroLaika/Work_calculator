from src.dao.base import BaseDAO
from src.projection.cases.models import Case


class CasesDAO(BaseDAO):
    model = Case