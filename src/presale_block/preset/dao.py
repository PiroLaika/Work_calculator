
from src.dao.base import BaseDAO
from src.presale_block.preset.models import Preset, PresetEquipment



class PresetDAO(BaseDAO):
    model = Preset

   
class PresetEquipmentDAO(BaseDAO):
    model = PresetEquipment