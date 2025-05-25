from pydantic import BaseModel, Field

from src.presale_block.tag2.schemas import STag2Return

class STag1Base(BaseModel):
    pos_name: str = Field(..., description="Позиционное обозначение tag1")
    description: str | None = Field(None, description="Описание tag1")

class STag1Add(STag1Base):
    case_id: int = Field(..., description="ID шкафа, в который входит tag1")

class STag1Return(STag1Base):
    id: int = Field(..., description="ID tag1")
    case_id: int = Field(..., description="ID шкафа, в который входит tag1")
    tag2s: list[STag2Return] = Field(..., description="Tag2 входящие в tag1")

    