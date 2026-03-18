from pydantic import BaseModel, Field

class SPresetBase(BaseModel):
    name: str = Field(..., description="Название пресета", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание пресета", max_length=80)

class SPresetAdd(SPresetBase):
    pass

class SPresetReturn(SPresetBase):
    id: int = Field(..., description="ID пресета", ge=1)

class SPresetBasicResponse(SPresetReturn):
    id: int = Field(..., description="ID пресета", ge=1)

class SPresetPUT(SPresetReturn):
    id: int = Field(..., description="ID пресета", ge=1)

class SPresetPATCH(BaseModel):
    id: int = Field(..., description="ID пресета", ge=1)
    name: str | None = Field(None, description="Название пресета", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание пресета", max_length=80)


class SPresetEquipmentBase(BaseModel):
    preset_id: int = Field(..., description="ID сборки", ge=1)
    type_property_id: int = Field(..., description="ID сочетания тип-свойство", ge=1)
    equipment_id: int = Field(..., description="ID оборудования", ge=1)


class SPresetEquipmentAdd(SPresetEquipmentBase):
    pass

class SPresetEquipmentBasicReturn(SPresetEquipmentBase):
    id: int = Field(..., description="ID", ge=1)

class SPresetEquipmentPUT(SPresetEquipmentBase):
    id: int = Field(..., description="ID", ge=1)

class SPresetEquipmentPATCH(BaseModel):
    id: int = Field(..., description="ID", ge=1)
    preset_id: int | None = Field(None, description="ID сборки", ge=1)
    type_property_id: int | None = Field(None, description="ID сочетания тип-свойство", ge=1)
    equipment_id: int | None = Field(None, description="ID оборудования", ge=1)
