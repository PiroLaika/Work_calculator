from pydantic import BaseModel, Field

from src.equipment_block.type_management.type.schemas import STypeBasicResponse


class STypeGroupBase(BaseModel):
    name: str = Field(..., description="Наименование группы", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание группы", max_length=80)

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)

class STypeGroupAdd(STypeGroupBase):
    pass

class STypeGroupUpdate(BaseModel):
    id: int = Field(..., description="ID группы", ge=1)
    name: str | None = Field(None, description="Наименование группы", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание группы", max_length=80)

class STypeGroupBasicResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)

class STypeGroupFullResponse(STypeGroupBase):
    id: int = Field(..., description="ID группы", ge=1)
    types: list[STypeBasicResponse] = Field(..., description="Типы входящие в группу")
