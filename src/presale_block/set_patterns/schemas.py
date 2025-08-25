from pydantic import BaseModel, Field
from src.presale_block.set_equipments.schemas import SSetEquipmentReturnForPresale

class SSetPatternBase(BaseModel):
    name: str = Field(..., description="Название шаблона сборки")
    description: str | None = Field(None, description="Описание шаблона сборки")


class SSetPatternAdd(SSetPatternBase):
    pass


class SSetReturn(SSetPatternBase):
    id: int = Field(..., description="ID шаблона сборки")
    set_pattern_types: list[SSetEquipmentReturnForPresale] = Field(..., description="Типы оборудования, которые входят в шаблон сборки")

class SSetPatternUpdate(BaseModel):
    id: int = Field(..., description="ID шаблона сборки")    
    name: str | None = Field(None, description="Название шаблона сборки")
    description: str | None = Field(None, description="Описание шаблона сборки")