from pydantic import BaseModel, Field

from src.presale_block.area.schemas import SAreaReturn, SAreaBasicReturn
from src.presale_block.set.schemas import SSetReturn, SSetBasicReturn

class SCaseBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное название шкафа", min_length=1, max_length=20)
    full_name: str = Field(..., description="Полное название шкафа", min_length=1, max_length=40)
    presale_id: int = Field(..., description="ID расчета, в который входит шкаф", ge=1)

class SCaseAdd(SCaseBase):
    pass

class SCaseReturn(SCaseBase):
    id: int = Field(..., description="ID шкафа", ge=1)
    sets: list[SSetReturn] = Field(..., description="Сборки входящие напрямую в шкаф")
    areas: list[SAreaReturn] = Field(..., description="Зоны шкафа")

class SCasePATCH(BaseModel):
    id: int = Field(..., description="ID шкафа", ge=1)
    short_name: str | None = Field(None, description="Сокращенное название шкафа", min_length=1, max_length=20)
    full_name: str | None = Field(None, description="Полное название шкафа", min_length=1, max_length=40)

class SCaseWithRootAreaReturn(SCaseBase):
    id: int = Field(..., description="ID шкафа", ge=1)
    areas: list[SAreaBasicReturn] = Field(..., description="Зоны шкафа")

class SCaseWithCaseSetRootAreaReturn(SCaseBase):
    id: int = Field(..., description="ID шкафа", ge=1)
    sets: list[SSetReturn] = Field(..., description="Сборки входящие напрямую в шкаф")    
    areas: list[SAreaBasicReturn] = Field(..., description="Зоны шкафа")
