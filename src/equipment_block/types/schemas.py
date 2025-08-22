from pydantic import BaseModel, Field

from src.equipment_block.propertys.schemas import SPropertyBasicResponse
from src.equipment_block.type_groups.schemas import STypeGroupBasicResponse

class STypeBase(BaseModel):
    name: str = Field(..., description="Наименование типа")
    description: str | None = Field(None, description="Описание типа")
    group_id: int = Field(..., description="ID группы типа")
    

class STypeBasicResponse(STypeBase):
    id: int = Field(..., description="ID типа")

class STypeFullResponse(STypeBase):
    id: int = Field(..., description="ID типа")
    properties: list[SPropertyBasicResponse] | None = Field(..., description="Свойства типа оборудования")
    group: STypeGroupBasicResponse = Field(..., description="Группа типа")

class STypeAdd(STypeBase):
    pass

class STypeUpdate(BaseModel):
    id: int = Field(..., description="ID типа")
    name: str | None = Field(None, description="Наименование типа")
    description: str | None = Field(None, description="Описание типа")
    group_id: int | None = Field(None, description="ID группы типа")