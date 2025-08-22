from pydantic import BaseModel, Field
from src.equipment_block.equipments.schemas import SEquipmentBasicResponse

class SSetEquipmentBase(BaseModel):

    set_id: int = Field(..., description="ID сборки")
    equipment_id: int = Field(..., description="ID оборудования")
    quantity: int = Field(1, description="Количество оборудования")


class SSetEquipmentAdd(SSetEquipmentBase):
    pass


class SSetEquipmentReturn(SSetEquipmentBase):
    id: int = Field(..., description="ID")


class SSetEquipmentReturnForPresale(SSetEquipmentBase):
    id: int = Field(..., description="ID")
    equipment: list[SEquipmentBasicResponse] = Field(..., description="Оборудование")
    
class SSetEquipmentUpdate(BaseModel):
    id: int = Field(..., description="ID")
    equipment_id: int | None = Field(None, description="ID оборудования")
    quantity: int | None = Field(None, description="Количество оборудования")