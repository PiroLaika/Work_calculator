from pydantic import BaseModel, Field
from src.presale_block.set_equipments.schemas import SSetEquipmentReturnForPresale

class SSetBase(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")


class SSetAdd(SSetBase):
    tag2_id: int = Field(..., description="ID tag2, в который входит сборка оборудование")


class SSetReturn(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")
    tag2_id: int = Field(..., description="ID tag2, в который входит сборка оборудование")
    set_equipments: list[SSetEquipmentReturnForPresale] = Field(..., description="Оборудование сборки")