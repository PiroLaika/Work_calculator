from pydantic import BaseModel, Field

from src.presale_block.equipment_sets.schemas import SEquipmentSetReturn


class STag2Base(BaseModel):
    pos_name: str = Field(..., description="Позиционное обозначение tag2")
    description: str | None = Field(None, description="Описание tag2")


class STag2Add(STag2Base):
    tag1_id: int = Field(..., description="ID tag1, в который входит tag2")


class STag2Return(STag2Base):
    id: int = Field(..., description="ID tag1")
    tag1_id: int = Field(..., description="ID tag1, в который входит tag2")
    eq_sets: list[SEquipmentSetReturn] = Field(
        ..., description="Сборки входящие в tag2"
    )
