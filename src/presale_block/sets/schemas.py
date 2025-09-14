from pydantic import BaseModel, Field

from src.equipment_block.equipments.schemas import SEquipmentFullResponse

class SSetBase(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(None, description="ID зоны, в которую входит сборка оборудование")
    case_id: int | None = Field(None, description="ID шкафа, в которую входит сборка оборудование")

class SSetInCaseAdd(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    case_id: int | None = Field(None, description="ID шкафа, в которую входит сборка оборудование")

class SSetInAreaAdd(BaseModel):
    name: str = Field(..., description="Название сборки оборудования")
    pos_name: str = Field(..., description="Позиционное обозначение оборудования")
    quantity: int = Field(1, description="Количество сборок")
    area_id: int | None = Field(None, description="ID зоны, в которую входит сборка оборудование")


class SSetUpdate(BaseModel):
    id: int = Field(..., description="ID сборки оборудования")
    name: str | None = Field(None, description="Название сборки оборудования")
    pos_name: str | None = Field(None, description="Позиционное обозначение оборудования")
    quantity: int | None = Field(None, description="Количество сборок")
    area_id : int | None = Field(None, description="ID зоны, в которую входит сборка оборудование")
    case_id: int | None = Field(None, description="ID шкафа, в которую входит сборка оборудование")



class SSetEquipmentBase(BaseModel):

    set_id: int = Field(..., description="ID сборки")
    equipment_id: int = Field(..., description="ID оборудования")
    quantity: int = Field(1, description="Количество оборудования")


class SSetEquipmentAdd(SSetEquipmentBase):
    pass


class SSetEquipmentBasicReturn(SSetEquipmentBase):
    id: int = Field(..., description="ID")


class SSetEquipmentReturnForPresale(SSetEquipmentBase):
    id: int = Field(..., description="ID")
    equipment: SEquipmentFullResponse = Field(..., description="Оборудование")
    
class SSetEquipmentUpdate(BaseModel):
    id: int = Field(..., description="ID")
    equipment_id: int | None = Field(None, description="ID оборудования")
    quantity: int | None = Field(None, description="Количество оборудования")




class SSetReturn(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")
    set_equipments: list[SSetEquipmentReturnForPresale] = Field(..., description="Оборудование сборки")

class SSetBasicReturn(SSetBase):
    id: int = Field(..., description="ID сборки оборудования")

