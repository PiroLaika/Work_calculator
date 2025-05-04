from src.dao.base import BaseDAO
from src.projection.presales.models import PreSale


class PreSalesDAO(BaseDAO):
    model = PreSale