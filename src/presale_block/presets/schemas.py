from pydantic import BaseModel, Field

class SPresetBase(BaseModel):
    name: str = Field(..., description="Название пресета")
    description: str | None = Field(None, description="Описание пресета")

class SPresetAdd(SPresetBase):
    pass

class SPresetReturn(SPresetBase):
    id: int = Field(..., description="ID пресета")

class SPreSetBasicResponse(SPresetReturn):
    id: int = Field(..., description="ID пресета")


class SPresetUpdate(BaseModel):
    id: int = Field(..., description="ID пресета")
    name: str | None = Field(None, description="Название пресета")
    description: str | None = Field(None, description="Описание пресета")


class SPresetEquipmentBase(BaseModel):

    preset_id: int = Field(..., description="ID сборки")
    type_property_id: int = Field(..., description="ID сочетания тип-свойство")
    equipment_id: int = Field(..., description="ID оборудования")


class SPresetEquipmentAdd(SPresetEquipmentBase):
    pass


class SPresetEquipmentReturn(SPresetEquipmentBase):
    id: int = Field(..., description="ID")

class SPresetEquipmentUpdate(BaseModel):
    id: int = Field(..., description="ID")
    type_property_id: int | None = Field(None, description="ID сочетания тип-свойство")
    equipment_id: int | None = Field(None, description="ID оборудования")