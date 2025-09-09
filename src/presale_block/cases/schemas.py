from pydantic import BaseModel, Field

from src.presale_block.areas.schemas import SAreaReturn
from src.presale_block.sets.schemas import SSetReturn

class SCaseBase(BaseModel):
    short_name: str = Field(..., description="Сокращенное название шкафа")
    full_name: str = Field(..., description="Полное название шкафа")

class SCaseAdd(SCaseBase):
    presale_id: int = Field(..., description="ID расчета, в который входит шкаф")

class SCaseReturn(SCaseBase):
    id: int = Field(..., description="ID шкафа")
    presale_id: int = Field(..., description="ID расчета, в который входит шкаф")
    sets: list[SSetReturn] = Field(..., description="Сборки входящие напрямую в шкаф")
    areas: list[SAreaReturn] = Field(..., description="Зоны шкафа")


class SCaseUpdate(BaseModel):
    id: int = Field(..., description="ID шкафа")
    short_name: str | None = Field(None, description="Сокращенное название шкафа")
    full_name: str | None = Field(None, description="Полное название шкафа")

