from pydantic import BaseModel, Field

from src.presale_block.set.schemas import SSetFullResponse

from typing_extensions import Self


class SAreaBase(BaseModel):
    name: str = Field(..., description="Название зоны", min_length=1, max_length=30)
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны", max_length=10)
    description: str | None = Field(None, description="Описание зоны", max_length=80)
    case_id: int | None = Field(None, description="ID шкафа, в который входит зона", ge=1)
    parent_id: int | None = Field(None, description="ID родительской зоны", ge=1)


class SAreaInCaseAdd(BaseModel):
    name: str = Field(..., description="Название зоны", min_length=1, max_length=30)
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны", max_length=10)
    description: str | None = Field(None, description="Описание зоны", max_length=80)
    case_id: int = Field(..., description="ID шкафа, в который входит зона", ge=1)


class SAreaInAreaAdd(BaseModel):
    name: str = Field(..., description="Название зоны", min_length=1, max_length=30)
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны", max_length=10)
    description: str | None = Field(None, description="Описание зоны", max_length=80)
    parent_id: int = Field(..., description="ID родительской зоны", ge=1)

class SAreaPUT(BaseModel):
    id: int = Field(..., description="ID зоны", ge=1)
    name: str = Field(..., description="Название зоны", min_length=1, max_length=30)
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны", max_length=10)
    description: str | None = Field(None, description="Описание зоны", max_length=80)

class SAreaPATCH(BaseModel):
    id: int = Field(..., description="ID зоны", ge=1)
    name: str | None = Field(None, description="Название зоны", min_length=1, max_length=30)
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны", max_length=10)
    description: str | None = Field(None, description="Описание зоны", max_length=80)

class SAreaFullResponse(SAreaBase):
    id: int = Field(..., description="ID зоны", ge=1)
    path: str | None = Field(None, description="Materialize path зоны")
    sets: list[SSetFullResponse] = Field(..., description="Set входящие в зону")
    children: list[Self] = Field(..., description="Area входящие в данную area")


class SAreaWithSetReturn(SAreaBase):
    id: int = Field(..., description="ID зоны", ge=1)
    path: str | None = Field(None, description="Materialize path зоны")
    sets: list[SSetFullResponse] = Field(..., description="Set входящие в зону")


class SAreaBasicResponse(SAreaBase):
    id: int = Field(..., description="ID зоны", ge=1)
    path: str | None = Field(None, description="Materialize path зоны")
