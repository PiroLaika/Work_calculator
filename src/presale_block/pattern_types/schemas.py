from pydantic import BaseModel, Field
from src.equipment_block.types.schemas import STypeBasicResponse

class SPatternTypeBase(BaseModel):
    quantity: int = Field(1, description="Количество оборудования")
    pattern_id: int = Field(..., description="ID сборки")
    type_property_id: int = Field(..., description="ID сочетания тип-свойство")        
    

class SPatternTypeAdd(SPatternTypeBase):
    pass


class SPatternTypeReturn(SPatternTypeBase):
    id: int = Field(..., description="ID")

class SPatternTypeUpdate(BaseModel):
    id: int = Field(..., description="ID")
    quantity: int | None = Field(None, description="Количество оборудования")
    type_property_id: int | None = Field(None, description="ID сочетания тип-свойство")      
    