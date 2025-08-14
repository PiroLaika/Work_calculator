from pydantic import BaseModel, Field


class SPresetEquipmentBase(BaseModel):

    preset_id: int = Field(..., description="ID сборки")
    type_property_id: int = Field(..., description="ID сочетания тип-свойство")
    equipment_id: int = Field(..., description="ID оборудования")


class SPresetEquipmentAdd(SPresetEquipmentBase):
    pass


class SPresetEquipmentReturn(SPresetEquipmentBase):
    id: int = Field(..., description="ID")

