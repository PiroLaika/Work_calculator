from pydantic import BaseModel, Field

from src.presale_block.case.schemas import SCaseFullResponse, SCaseWithRootAreaReturn, SCaseWithCaseSetRootAreaReturn

class SPresaleBase(BaseModel):
    name: str = Field(..., description="Название расчета", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание расчета", max_length=80)
    preset_id: int = Field(..., description="ID пресета расчета", ge=1)

class SPresaleBasicResponse(SPresaleBase):
    id: int = Field(..., description="ID расчета", ge=1)


class SPresaleFullResponse(SPresaleBase):
    id: int = Field(..., description="ID расчета", ge=1)
    cases: list[SCaseFullResponse] = Field(..., description="Шкафы расчета")


class SPresaleAdd(SPresaleBase):
    pass

class SPresalePUT(SPresaleBase):
    id: int = Field(..., description="ID расчета", ge=1)

class SPresalePATCH(BaseModel):
    id: int = Field(..., description="ID расчета", ge=1)
    name: str | None = Field(None, description="Название расчета", min_length=1, max_length=30)
    description: str | None = Field(None, description="Описание расчета", max_length=80)
    preset_id: int | None = Field(None, description="ID пресета расчета")

class SPresaleFilter(BaseModel):
    id: int | None = Field(None, description="ID расчета", ge=1)
    name: str | None = Field(None, description="Название расчета", min_length=1, max_length=30)

class SPresaleWithRootAreaResponse(SPresaleBase):
    id: int = Field(..., description="ID расчета", ge=1)
    cases: list[SCaseWithRootAreaReturn] = Field(..., description="Шкафы расчета")

class SPresaleWithCaseSetAndRootAreaResponse(SPresaleBase):
    id: int = Field(..., description="ID расчета", ge=1)
    cases: list[SCaseWithCaseSetRootAreaReturn] = Field(..., description="Шкафы расчета")
    