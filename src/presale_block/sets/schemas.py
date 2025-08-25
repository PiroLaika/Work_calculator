from pydantic import BaseModel, Field
from src.presale_block.set_equipments.schemas import SSetEquipmentReturnForPresale

class SSetBase(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    area_id: int = Field(..., description="ID зоны, в которую входит сборка оборудование")

class SSetAdd(SSetBase):
    pass


class SSetReturn(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")
    set_equipments: list[SSetEquipmentReturnForPresale] = Field(..., description="Оборудование сборки")

class SSetUpdate(BaseModel):
    id: int = Field(..., description="ID сборки оборудования")
    name: str | None = Field(None, description="Название сборки оборудования")
    pos_name: str | None = Field(None, description="Позиционное обозначение оборудования")
    quantity: int | None = Field(None, description="Количество сборок")
