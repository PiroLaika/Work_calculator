from src.dao.base import BaseDAO
from src.presale_block.case.models import Case

from src.presale_block.presale.schemas import SPresaleWithRootAreaResponse, SPresaleWithCaseSetAndRootAreaResponse
from src.presale_block.set.schemas import SSetReturn

class CaseDAO(BaseDAO):
    model = Case



