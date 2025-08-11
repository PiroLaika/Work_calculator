from pydantic import BaseModel, Field
from src.equipment_block.types.schemas import STypeBasicResponse

class SPatternTypeBase(BaseModel):

    pattern_id: int = Field(..., description="ID сборки")
    type_property_id: int = Field(..., description="ID сочетания тип-свойство")
        
    

class SPatternTypeAdd(SPatternTypeBase):
    pass


class SPatternTypeReturn(SPatternTypeBase):
    id: int = Field(..., description="ID")


    