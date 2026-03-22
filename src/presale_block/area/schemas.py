from pydantic import BaseModel, Field

from src.presale_block.set.schemas import SSetFullResponse, SSetBasicReturn

from typing_extensions import Self


class SAreaBase(BaseModel):
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")
    case_id: int | None = Field(None, description="ID шкафа, в который входит зона")
    parent_id: int | None = Field(None, description="ID родительской зоны")


class SAreaInCaseAdd(BaseModel):
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")
    case_id: int = Field(..., description="ID шкафа, в который входит зона")


class SAreaInAreaAdd(BaseModel):
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")
    parent_id: int = Field(..., description="ID родительской зоны")

class SAreaPUT(BaseModel):
    id: int = Field(..., description="ID зоны")
    name: str = Field(..., description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")

class SAreaPATCH(BaseModel):
    id: int = Field(..., description="ID зоны")
    name: str | None = Field(None, description="Название зоны")
    pos_name: str | None = Field(None, description="Позиционное обозначение зоны")
    description: str | None = Field(None, description="Описание зоны")

class SAreaFullResponse(SAreaBase):
    id: int = Field(..., description="ID зоны")
    path: str | None = Field(None, description="Materialize path зоны")
    sets: list[SSetFullResponse] = Field(..., description="Set входящие в зону")
    children: list[Self] = Field(..., description="Area входящие в данную area")


class SAreaWithSetReturn(SAreaBase):
    id: int = Field(..., description="ID зоны")
    path: str | None = Field(None, description="Materialize path зоны")
    sets: list[SSetFullResponse] = Field(..., description="Set входящие в зону")


class SAreaBasicResponse(SAreaBase):
    id: int = Field(..., description="ID зоны")
    path: str | None = Field(None, description="Materialize path зоны")
