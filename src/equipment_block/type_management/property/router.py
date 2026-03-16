from fastapi import APIRouter

from src.dependencies import get_session
from src.equipment_block.type_management.property.service import PropertyService
from src.equipment_block.type_management.property.schemas import (
    SPropertyBasicResponse,
    SPropertyAdd,
    SPropertyUpdate,
)


router = APIRouter(prefix="/property", tags=["Работа с свойствами"])

