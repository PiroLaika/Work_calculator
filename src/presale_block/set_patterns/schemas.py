from pydantic import BaseModel, Field
from src.presale_block.set.schemas import SSetEquipmentForPresaleResponse

class SSetPatternBase(BaseModel):
    name: str = Field(..., description="Название шаблона сборки")
    description: str | None = Field(None, description="Описание шаблона сборки")


class SSetPatternAdd(SSetPatternBase):
    pass


class SSetReturn(SSetPatternBase):
    id: int = Field(..., description="ID шаблона сборки")
    set_pattern_types: list[SSetEquipmentForPresaleResponse] = Field(..., description="Типы оборудования, которые входят в шаблон сборки")

class SSetPatternUpdate(BaseModel):
    id: int = Field(..., description="ID шаблона сборки")    
    name: str | None = Field(None, description="Название шаблона сборки")
    description: str | None = Field(None, description="Описание шаблона сборки")


class SSetPatternTypeBase(BaseModel):
    quantity: int = Field(1, description="Количество оборудования")
    pattern_id: int = Field(..., description="ID сборки")
    type_property_id: int = Field(..., description="ID сочетания тип-свойство")        
    

class SSetPatternTypeAdd(SSetPatternTypeBase):
    pass


class SSetPatternTypeReturn(SSetPatternTypeBase):
    id: int = Field(..., description="ID")

class SSetPatternTypeUpdate(BaseModel):
    id: int = Field(..., description="ID")
    quantity: int | None = Field(None, description="Количество оборудования")
    type_property_id: int | None = Field(None, description="ID сочетания тип-свойство")     