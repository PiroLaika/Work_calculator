from pydantic import BaseModel, Field

from src.presale_block.sets.schemas import SSetReturn

class SAreaBase(BaseModel):
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")
    case_id: int = Field(..., description="ID шкафа, в который входит зона")
    parrent_id: int | None = Field(None, description="ID родительской зоны")   
class SAreaAdd(SAreaBase):
    pass

class SAreaReturn(SAreaBase):
    id: int = Field(..., description="ID зоны")
    case_id: int = Field(..., description="ID шкафа, в который входит зону")
    sets: list[SSetReturn] = Field(..., description="Set входящие в зону")

    