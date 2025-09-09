from pydantic import BaseModel, Field

from src.presale_block.sets.schemas import SSetReturn

from typing_extensions import Self

class SAreaBase(BaseModel):
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")
    case_id: int | None = Field(None, description="ID шкафа, в который входит зона")
    parent_id: int | None = Field(None, description="ID родительской зоны")
    
class SAreaAdd(SAreaBase):
    pass

class SAreaReturn(SAreaBase):
    id: int = Field(..., description="ID зоны")
    sets: list[SSetReturn] = Field(..., description="Set входящие в зону")
    children: list[Self] = Field(..., description="Area входящие в данную area")

class SAreaBasicReturn(SAreaBase):
    id: int = Field(..., description="ID зоны")


