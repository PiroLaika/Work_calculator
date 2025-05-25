from pydantic import BaseModel, Field


class SEquipmentSetBase(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")


class SEquipmentSetAdd(SEquipmentSetBase):
    tag2_id: int = Field(..., description="ID tag2, в который входит сборка оборудование")


class SEquipmentSetReturn(SEquipmentSetBase):
    id: int = Field(..., description="ID сборки оборудования")
    tag2_id: int = Field(..., description="ID tag2, в который входит сборка оборудование")
